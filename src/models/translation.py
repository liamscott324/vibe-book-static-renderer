from typing import Optional
from pydantic import BaseModel, Field


class TranslationResponse(BaseModel):
    translations: dict[str, str] = Field(
        description="Translation map with language codes as keys (es, fr, de)"
    )
    
    def validate_languages(self) -> bool:
        required_langs = {"es", "fr", "de"}
        if not all(lang in self.translations for lang in required_langs):
            return False
        if not all(isinstance(v, str) and v.strip() for v in self.translations.values()):
            return False
        return True


class TranslationResult(BaseModel):
    book_id: str
    original_text: str
    translations: dict[str, str]
    success: bool
    error: Optional[str] = None
    from_cache: bool = False
