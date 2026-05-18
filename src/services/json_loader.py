import json
from pathlib import Path
from typing import Optional
import logging

from pydantic import ValidationError
from src.models.book import BookCollection

logger = logging.getLogger("brightlearn")


class JSONLoader:
    
    @staticmethod
    def load_from_file(file_path: Path) -> Optional[BookCollection]:
        try:
            logger.info(f"Loading JSON from: {file_path}")
            
            if not file_path.exists():
                logger.error(f"File not found: {file_path}")
                return None
            
            content = file_path.read_text(encoding="utf-8")
            data = json.loads(content)
            
            collection = BookCollection(**data)
            logger.info(f"Successfully loaded {collection.total_books} books from {file_path.name}")
            
            return collection
            
        except json.JSONDecodeError as e:
            logger.error(f"Invalid JSON in {file_path.name}: {e}")
            return None
        except ValidationError as e:
            logger.error(f"JSON validation failed for {file_path.name}: {e}")
            return None
        except Exception as e:
            logger.error(f"Unexpected error loading {file_path.name}: {e}")
            return None
