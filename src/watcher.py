from pathlib import Path

from src.config import (
    BATCH_PROCESS_DIR, LOGS_DIR, RENDERED_DIR, TEMPLATES_DIR, STATIC_DIR,
    TRANSLATION_CACHE_FILE, LLMConfig
)
from src.services.logging_config import setup_logging
from src.services.json_loader import JSONLoader
from src.services.translator import Translator
from src.services.renderer import StaticRenderer
from src.services.file_watcher import FileWatcher

logger = setup_logging(LOGS_DIR)


def process_json_file(input_file: Path):
    logger.info(f"Processing file: {input_file.name}")
    
    try:
        LLMConfig.validate()
    except ValueError as e:
        logger.error(f"Configuration error: {e}")
        logger.error("Please check your .env file")
        return
    
    collection = JSONLoader.load_from_file(input_file)
    
    if not collection:
        logger.error(f"Failed to load JSON from {input_file.name}")
        return
    
    dataset_name = input_file.stem
    
    translator = Translator(TRANSLATION_CACHE_FILE)
    renderer = StaticRenderer(TEMPLATES_DIR, STATIC_DIR, RENDERED_DIR, translator)
    
    try:
        renderer.render_collection(collection, dataset_name)
        logger.info(f"Successfully rendered {collection.total_books} books to rendered/{dataset_name}/")
    except Exception as e:
        logger.error(f"Rendering failed for {input_file.name}: {e}", exc_info=True)


def main():
    logger.info("BrightLearn Static Book Renderer - Batch Watcher Mode")
    
    try:
        LLMConfig.validate()
    except ValueError as e:
        logger.error(f"Configuration error: {e}")
        logger.error("Please create a .env file with required settings")
        return
    
    watcher = FileWatcher(BATCH_PROCESS_DIR, process_json_file)
    watcher.start()


if __name__ == "__main__":
    main()
