import json
import hashlib
from pathlib import Path
from typing import Optional
from datetime import datetime
import logging

logger = logging.getLogger("brightlearn")


class TranslationCache:
    
    def __init__(self, cache_file: Path):
        self.cache_file = cache_file
        self._cache = self._load_cache()
    
    def _load_cache(self) -> dict:
        if self.cache_file.exists():
            try:
                content = self.cache_file.read_text(encoding="utf-8")
                return json.loads(content)
            except Exception as e:
                logger.warning(f"Failed to load translation cache: {e}")
                return {}
        return {}
    
    def _save_cache(self):
        try:
            self.cache_file.parent.mkdir(parents=True, exist_ok=True)
            self.cache_file.write_text(
                json.dumps(self._cache, indent=2, ensure_ascii=False),
                encoding="utf-8"
            )
        except Exception as e:
            logger.error(f"Failed to save translation cache: {e}")
    
    def _generate_key(self, book_id: str, description: str) -> str:
        text_hash = hashlib.sha256(description.encode()).hexdigest()[:16]
        return f"{book_id}_{text_hash}"
    
    def get(self, book_id: str, description: str) -> Optional[dict[str, str]]:
        key = self._generate_key(book_id, description)
        cached = self._cache.get(key)
        
        if cached and "translations" in cached:
            logger.debug(f"Cache hit for book_id={book_id}")
            return cached["translations"]
        
        logger.debug(f"Cache miss for book_id={book_id}")
        return None
    
    def set(self, book_id: str, description: str, translations: dict[str, str]):
        key = self._generate_key(book_id, description)
        self._cache[key] = {
            "translations": translations,
            "cached_at": datetime.utcnow().isoformat() + "Z"
        }
        self._save_cache()
        logger.debug(f"Cached translations for book_id={book_id}")
