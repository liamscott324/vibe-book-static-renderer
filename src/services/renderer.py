import shutil
from pathlib import Path
import logging
from typing import Optional

from jinja2 import Environment, FileSystemLoader

from src.models.book import Book, BookCollection, Chapter, Section
from src.services.slugify import slugify
from src.services.translator import Translator

logger = logging.getLogger("brightlearn")


class StaticRenderer:
    
    def __init__(self, templates_dir: Path, static_dir: Path, output_dir: Path, translator: Translator):
        self.templates_dir = templates_dir
        self.static_dir = static_dir
        self.output_dir = output_dir
        self.translator = translator
        
        self.env = Environment(loader=FileSystemLoader(str(templates_dir)))
    
    def render_collection(self, collection: BookCollection, dataset_name: str):
        logger.info(f"Starting render for dataset: {dataset_name}")
        
        site_dir = self.output_dir / dataset_name
        
        if site_dir.exists():
            logger.info(f"Removing existing output directory: {site_dir}")
            shutil.rmtree(site_dir)
        
        site_dir.mkdir(parents=True, exist_ok=True)
        
        self._copy_static_assets(site_dir)
        
        books_with_slugs = []
        for book in collection.books:
            book_slug = slugify(book.book_title)
            books_with_slugs.append({
                "book": book,
                "slug": book_slug
            })
        
        self._render_site_index(site_dir, collection, books_with_slugs)
        
        for item in books_with_slugs:
            self._render_book(site_dir, item["book"], item["slug"])
        
        logger.info(f"Render complete. Output: {site_dir}")
    
    def _copy_static_assets(self, site_dir: Path):
        assets_dir = site_dir / "assets"
        assets_dir.mkdir(exist_ok=True)
        
        css_dest = assets_dir / "css"
        js_dest = assets_dir / "js"
        
        css_dest.mkdir(exist_ok=True)
        js_dest.mkdir(exist_ok=True)
        
        css_src = self.static_dir / "css" / "styles.css"
        js_src = self.static_dir / "js" / "app.js"
        
        if css_src.exists():
            shutil.copy2(css_src, css_dest / "styles.css")
        
        if js_src.exists():
            shutil.copy2(js_src, js_dest / "app.js")
        
        logger.debug("Static assets copied")
    
    def _render_site_index(self, site_dir: Path, collection: BookCollection, books_with_slugs: list):
        template = self.env.get_template("site_index.html")
        
        books_data = []
        for item in books_with_slugs:
            books_data.append({
                **item["book"].model_dump(),
                "slug": item["slug"]
            })
        
        html = template.render(
            total_books=collection.total_books,
            books=books_data,
            home_url="index.html",
            assets_path="assets"
        )
        
        index_file = site_dir / "index.html"
        index_file.write_text(html, encoding="utf-8")
        logger.info(f"Generated site index: {index_file}")
    
    def _render_book(self, site_dir: Path, book: Book, book_slug: str):
        logger.info(f"Rendering book: {book.book_title}")
        
        translation_result = self.translator.translate_book_description(book)
        
        book_dir = site_dir / "books" / book_slug
        book_dir.mkdir(parents=True, exist_ok=True)
        
        chapters_with_slugs = []
        for chapter in book.table_of_contents:
            chapter_slug = slugify(f"chapter-{chapter.chapter_number}-{chapter.chapter_title}")
            chapters_with_slugs.append({
                "chapter": chapter,
                "slug": chapter_slug
            })
        
        self._render_book_index(book_dir, book, chapters_with_slugs, translation_result, book_slug)
        
        for i, item in enumerate(chapters_with_slugs):
            prev_chapter = chapters_with_slugs[i - 1] if i > 0 else None
            next_chapter = chapters_with_slugs[i + 1] if i < len(chapters_with_slugs) - 1 else None
            
            self._render_chapter(
                book_dir,
                book,
                item["chapter"],
                item["slug"],
                book_slug,
                prev_chapter,
                next_chapter
            )
    
    def _render_book_index(self, book_dir: Path, book: Book, chapters_with_slugs: list, translation_result, book_slug: str):
        template = self.env.get_template("book_index.html")
        
        chapters_data = []
        for item in chapters_with_slugs:
            sections_with_slugs = []
            for section in item["chapter"].sections:
                section_slug = slugify(section.title)
                sections_with_slugs.append({
                    **section.model_dump(),
                    "slug": section_slug
                })
            
            chapters_data.append({
                **item["chapter"].model_dump(),
                "slug": item["slug"],
                "sections": sections_with_slugs
            })
        
        book_data = book.model_dump()
        book_data["table_of_contents"] = chapters_data
        
        html = template.render(
            book=book_data,
            translations=translation_result.translations if translation_result.success else None,
            translation_success=translation_result.success,
            home_url="../../index.html",
            assets_path="../../assets"
        )
        
        index_file = book_dir / "index.html"
        index_file.write_text(html, encoding="utf-8")
        logger.debug(f"Generated book index: {index_file}")
    
    def _render_chapter(self, book_dir: Path, book: Book, chapter: Chapter, chapter_slug: str, 
                       book_slug: str, prev_chapter: Optional[dict], next_chapter: Optional[dict]):
        template = self.env.get_template("chapter.html")
        
        chapter_dir = book_dir / chapter_slug
        chapter_dir.mkdir(exist_ok=True)
        
        sections_with_slugs = []
        for section in chapter.sections:
            section_slug = slugify(section.title)
            sections_with_slugs.append({
                "section": section,
                "slug": section_slug
            })
        
        chapter_data = chapter.model_dump()
        chapter_data["sections"] = [
            {**item["section"].model_dump(), "slug": item["slug"]}
            for item in sections_with_slugs
        ]
        
        html = template.render(
            book=book,
            chapter=chapter_data,
            prev_chapter=prev_chapter,
            next_chapter=next_chapter,
            home_url="../../../index.html",
            book_url="../index.html",
            assets_path="../../../assets"
        )
        
        index_file = chapter_dir / "index.html"
        index_file.write_text(html, encoding="utf-8")
        logger.debug(f"Generated chapter: {index_file}")
        
        for i, item in enumerate(sections_with_slugs):
            prev_section = sections_with_slugs[i - 1] if i > 0 else None
            next_section = sections_with_slugs[i + 1] if i < len(sections_with_slugs) - 1 else None
            
            self._render_section(
                chapter_dir,
                book,
                chapter,
                item["section"],
                item["slug"],
                book_slug,
                chapter_slug,
                prev_section,
                next_section
            )
    
    def _render_section(self, chapter_dir: Path, book: Book, chapter: Chapter, section: Section,
                       section_slug: str, book_slug: str, chapter_slug: str,
                       prev_section: Optional[dict], next_section: Optional[dict]):
        template = self.env.get_template("section.html")
        
        html = template.render(
            book=book,
            chapter=chapter,
            section=section,
            prev_section=prev_section,
            next_section=next_section,
            home_url="../../../index.html",
            book_url="../index.html",
            chapter_url="index.html",
            assets_path="../../../assets"
        )
        
        section_file = chapter_dir / f"{section_slug}.html"
        section_file.write_text(html, encoding="utf-8")
        logger.debug(f"Generated section: {section_file}")
