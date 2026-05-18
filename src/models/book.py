from typing import Optional
from pydantic import BaseModel, Field


class Author(BaseModel):
    name: str
    profile_url: Optional[str] = None


class Statistics(BaseModel):
    chapters: int
    sections: int
    reads: int = 0
    downloads: int = 0


class Section(BaseModel):
    title: str
    url: str


class Chapter(BaseModel):
    chapter_number: int
    chapter_title: str
    sections: list[Section] = Field(default_factory=list)


class RelatedBook(BaseModel):
    title: str
    url: str
    cover_image_url: Optional[str] = None


class Book(BaseModel):
    url: str
    page_title: Optional[str] = None
    book_title: str
    cover_image_url: Optional[str] = None
    author: Optional[Author] = None
    book_id: str
    start_reading_url: Optional[str] = None
    pdf_download_url: Optional[str] = None
    podcast_available: bool = False
    statistics: Statistics
    description: str
    table_of_contents: list[Chapter] = Field(default_factory=list)
    related_books: list[RelatedBook] = Field(default_factory=list)
    report_abuse_url: Optional[str] = None


class BookCollection(BaseModel):
    source: str
    extraction_date: str
    total_books: int
    books: list[Book]
