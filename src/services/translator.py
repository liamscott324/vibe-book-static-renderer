import logging
from pathlib import Path

from src.models.book import Book
from src.models.translation import TranslationResult
from src.services.llm_client import LLMClient
from src.services.cache import TranslationCache

logger = logging.getLogger("brightlearn")


class Translator:
    
    def __init__(self, cache_file: Path):
        self.llm_client = LLMClient()
        self.cache = TranslationCache(cache_file)
    
    def translate_book_description(self, book: Book) -> TranslationResult:
        if not book.description or not book.description.strip():
            logger.warning(f"Empty description for book_id={book.book_id}, skipping translation")
            return TranslationResult(
                book_id=book.book_id,
                original_text=book.description,
                translations={"es": book.description, "fr": book.description, "de": book.description},
                success=False,
                error="Empty description",
                from_cache=False
            )
        
        cached_translations = self.cache.get(book.book_id, book.description)
        
        if cached_translations:
            logger.info(f"Using cached translations for book_id={book.book_id}")
            return TranslationResult(
                book_id=book.book_id,
                original_text=book.description,
                translations=cached_translations,
                success=True,
                from_cache=True
            )
        
        logger.info(f"Translating description for book_id={book.book_id} (title: {book.book_title})")
        
        translations = self.llm_client.translate(book.book_id, book.description)
        
        if translations:
            self.cache.set(book.book_id, book.description, translations)
            return TranslationResult(
                book_id=book.book_id,
                original_text=book.description,
                translations=translations,
                success=True,
                from_cache=False
            )
        else:
            logger.error(f"Translation failed for book_id={book.book_id}, using English fallback")
            fallback = {
                "es": book.description,
                "fr": book.description,
                "de": book.description
            }
            return TranslationResult(
                book_id=book.book_id,
                original_text=book.description,
                translations=fallback,
                success=False,
                error="LLM translation failed after retries",
                from_cache=False
            )
