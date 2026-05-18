import argparse
import sys
from pathlib import Path

from src.config import (
    LOGS_DIR, RENDERED_DIR, TEMPLATES_DIR, STATIC_DIR,
    TRANSLATION_CACHE_FILE, LLMConfig
)
from src.services.logging_config import setup_logging
from src.services.json_loader import JSONLoader
from src.services.translator import Translator
from src.services.renderer import StaticRenderer

logger = setup_logging(LOGS_DIR)


def process_json_file(input_file: Path):
    logger.info(f"Processing file: {input_file}")
    
    try:
        LLMConfig.validate()
    except ValueError as e:
        logger.error(f"Configuration error: {e}")
        logger.error("Please check your .env file")
        return False
    
    collection = JSONLoader.load_from_file(input_file)
    
    if not collection:
        logger.error(f"Failed to load JSON from {input_file}")
        return False
    
    dataset_name = input_file.stem
    
    translator = Translator(TRANSLATION_CACHE_FILE)
    renderer = StaticRenderer(TEMPLATES_DIR, STATIC_DIR, RENDERED_DIR, translator)
    
    try:
        renderer.render_collection(collection, dataset_name)
        output_path = RENDERED_DIR / dataset_name / "index.html"
        logger.info(f"Successfully rendered {collection.total_books} books to rendered/{dataset_name}/")
        logger.info(f"Open rendered/{dataset_name}/index.html in your browser")
        print(f"\n✅ Render complete! Open in browser with:")
        print(f"   xdg-open {output_path}")
        return True
    except Exception as e:
        logger.error(f"Rendering failed: {e}", exc_info=True)
        return False


def main():
    parser = argparse.ArgumentParser(
        description="BrightLearn Static Book Renderer - Process a JSON file and generate static HTML pages"
    )
    parser.add_argument(
        "--input",
        "-i",
        type=str,
        required=True,
        help="Path to the input JSON file"
    )
    
    args = parser.parse_args()
    
    input_path = Path(args.input)
    
    if not input_path.exists():
        logger.error(f"Input file not found: {input_path}")
        sys.exit(1)
    
    if not input_path.suffix == ".json":
        logger.error(f"Input file must be a JSON file: {input_path}")
        sys.exit(1)
    
    success = process_json_file(input_path)
    
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
