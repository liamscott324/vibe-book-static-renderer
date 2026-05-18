import json
import time
import random
import logging
from typing import Optional

import httpx
from json_repair import repair_json
from pydantic import ValidationError

from src.config import LLMConfig
from src.models.translation import TranslationResponse

logger = logging.getLogger("brightlearn")

SYSTEM_PROMPT = """You are a professional translator. Translate the provided English text into Spanish, French, and German.

CRITICAL: Your response must be ONLY the JSON object below. Do not include any markdown code blocks, explanations, or additional text before or after the JSON.

Output format (copy this structure exactly):
{
  "translations": {
    "es": "Spanish translation here",
    "fr": "French translation here",
    "de": "German translation here"
  }
}

Start your response with { and end with }. Nothing else."""


class LLMClient:
    
    def __init__(self):
        self.base_url = LLMConfig.BASE_URL
        self.api_key = LLMConfig.API_KEY
        self.model = LLMConfig.MODEL
        self.temperature = LLMConfig.TEMPERATURE
        self.max_tokens = LLMConfig.MAX_TOKENS
        self.timeout = LLMConfig.TIMEOUT_SECONDS
        self.max_retries = LLMConfig.MAX_RETRIES
    
    def _calculate_backoff(self, attempt: int) -> float:
        base_delay = 2 ** attempt
        jitter = random.uniform(0, 1)
        return min(base_delay + jitter, 60)
    
    def _extract_json(self, text: str) -> str:
        text = text.strip()
        
        start_idx = text.find('{')
        end_idx = text.rfind('}')
        
        if start_idx != -1 and end_idx != -1 and end_idx > start_idx:
            return text[start_idx:end_idx + 1]
        
        return text
    
    def _parse_and_validate_response(self, response_text: str) -> Optional[TranslationResponse]:
        cleaned_text = self._extract_json(response_text)
        
        try:
            data = json.loads(cleaned_text)
            translation_resp = TranslationResponse(**data)
            
            if not translation_resp.validate_languages():
                logger.warning("Translation response missing required languages or has empty values")
                return None
            
            return translation_resp
            
        except json.JSONDecodeError as e:
            logger.debug(f"JSON decode error: {e}. Attempting repair...")
            try:
                repaired = repair_json(cleaned_text)
                data = json.loads(repaired)
                translation_resp = TranslationResponse(**data)
                
                if not translation_resp.validate_languages():
                    logger.warning("Repaired translation response invalid")
                    return None
                
                logger.debug("Successfully repaired malformed JSON")
                return translation_resp
                
            except Exception as repair_error:
                logger.error(f"JSON repair failed: {repair_error}")
                return None
        
        except ValidationError as e:
            logger.error(f"Translation response validation failed: {e}")
            return None
    
    def translate(self, book_id: str, description: str) -> Optional[dict[str, str]]:
        user_prompt = f"Translate this book description:\n\n{description}"
        
        for attempt in range(1, self.max_retries + 1):
            try:
                logger.debug(f"LLM call attempt {attempt}/{self.max_retries} for book_id={book_id}")
                
                payload = {
                    "model": self.model,
                    "messages": [
                        {"role": "system", "content": SYSTEM_PROMPT},
                        {"role": "user", "content": user_prompt}
                    ],
                    "temperature": self.temperature,
                    "max_tokens": self.max_tokens
                }
                
                headers = {
                    "Content-Type": "application/json",
                    "Authorization": f"Bearer {self.api_key}"
                }
                
                with httpx.Client(timeout=httpx.Timeout(self.timeout)) as client:
                    response = client.post(
                        f"{self.base_url}/chat/completions",
                        json=payload,
                        headers=headers
                    )
                    
                    if response.status_code == 429:
                        retry_after = response.headers.get("Retry-After")
                        if retry_after:
                            wait_time = int(retry_after)
                            logger.warning(f"Rate limit (429) for book_id={book_id}. Retry-After: {wait_time}s")
                        else:
                            wait_time = self._calculate_backoff(attempt)
                            logger.warning(f"Rate limit (429) for book_id={book_id}. Backoff: {wait_time:.1f}s")
                        
                        if attempt < self.max_retries:
                            time.sleep(wait_time)
                            continue
                        else:
                            logger.error(f"Max retries reached after rate limit for book_id={book_id}")
                            return None
                    
                    response.raise_for_status()
                    
                    result = response.json()
                    
                    if "choices" not in result or not result["choices"]:
                        logger.error(f"Invalid LLM response structure for book_id={book_id}")
                        if attempt < self.max_retries:
                            time.sleep(self._calculate_backoff(attempt))
                            continue
                        return None
                    
                    content = result["choices"][0]["message"]["content"]
                    
                    translation_resp = self._parse_and_validate_response(content)
                    
                    if translation_resp:
                        logger.info(f"Successfully translated book_id={book_id}")
                        return translation_resp.translations
                    else:
                        logger.warning(f"Invalid translation response for book_id={book_id}, attempt {attempt}/{self.max_retries}")
                        if attempt < self.max_retries:
                            time.sleep(self._calculate_backoff(attempt))
                            continue
                        return None
            
            except httpx.TimeoutException:
                logger.warning(f"Timeout for book_id={book_id}, attempt {attempt}/{self.max_retries}")
                if attempt < self.max_retries:
                    time.sleep(self._calculate_backoff(attempt))
                    continue
                logger.error(f"Max retries reached after timeout for book_id={book_id}")
                return None
            
            except httpx.ConnectError as e:
                logger.warning(f"Connection error for book_id={book_id}: {e}, attempt {attempt}/{self.max_retries}")
                if attempt < self.max_retries:
                    time.sleep(self._calculate_backoff(attempt))
                    continue
                logger.error(f"Max retries reached after connection error for book_id={book_id}")
                return None
            
            except httpx.HTTPStatusError as e:
                if e.response.status_code >= 500:
                    logger.warning(f"Server error {e.response.status_code} for book_id={book_id}, attempt {attempt}/{self.max_retries}")
                    if attempt < self.max_retries:
                        time.sleep(self._calculate_backoff(attempt))
                        continue
                logger.error(f"HTTP error {e.response.status_code} for book_id={book_id}")
                return None
            
            except Exception as e:
                logger.error(f"Unexpected error for book_id={book_id}: {e}")
                if attempt < self.max_retries:
                    time.sleep(self._calculate_backoff(attempt))
                    continue
                return None
        
        logger.error(f"All retry attempts exhausted for book_id={book_id}")
        return None
