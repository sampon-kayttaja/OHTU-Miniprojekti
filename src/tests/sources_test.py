import sys
import tempfile
import unittest
from pathlib import Path
from flask import Flask

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

# pylint: disable=import-error,wrong-import-position
import db_helper
import sources


class TestSources(unittest.TestCase):
    def setUp(self):
        self.temp_directory = tempfile.TemporaryDirectory()  # pylint: disable=consider-using-with
        self.addCleanup(self.temp_directory.cleanup)

        self.app = Flask(__name__)
        database_path = Path(self.temp_directory.name) / "test.db"
        self.app.config["DATABASE_URL"] = f"sqlite:///{database_path}"
        self.app_context = self.app.app_context()
        self.app_context.push()
        self.addCleanup(self.app_context.pop)

        self.book, self.article, self.inproceedings = self._insert_test_sources()

    def _insert_test_sources(self):
        db_helper.init_database()

        self.book = {
            "id": 1,
            "author": "Author",
            "title": "Title",
            "year": "2024",
            "publisher": "Publisher",
        }
        self.article = {
            "id": 1,
            "author": "Author",
            "title": "Title",
            "journal": "Journal",
            "year": "2024",
            "volume": "1",
            "pages": "10-20",
        }
        self.inproceedings = {
            "id": 1,
            "author": "Author",
            "title": "Title",
            "year": "2024",
            "booktitle": "Conference",
        }

        sources.insert_book("Author", "Title", "2024", "Publisher")
        sources.insert_article(("Author", "Title", "Journal", "2024", "1", "10-20"))
        sources.insert_inproceedings(("Author", "Title", "2024", "Conference"))
        return self.book, self.article, self.inproceedings

    def test_get_all_books_returns_books(self):
        self.assertEqual(sources.get_all_books(), [self.book])

    def test_get_book_by_id_returns_book(self):
        self.assertEqual(sources.get_book_by_id(1), self.book)

    def test_get_unknown_book_returns_none(self):
        self.assertIsNone(sources.get_book_by_id(99))

    def test_get_all_articles_returns_articles(self):
        self.assertEqual(sources.get_all_articles(), [self.article])

    def test_get_article_by_id_returns_article(self):
        self.assertEqual(sources.get_article_by_id(1), self.article)

    def test_get_unknown_article_returns_none(self):
        self.assertIsNone(sources.get_article_by_id(99))

    def test_get_all_inproceedings_returns_inproceedings(self):
        self.assertEqual(
            sources.get_all_inproceedings(), [self.inproceedings]
        )

    def test_get_inproceedings_by_id_returns_inproceedings(self):
        self.assertEqual(
            sources.get_inproceedings_by_id(1), self.inproceedings
        )

    def test_get_unknown_inproceedings_returns_none(self):
        self.assertIsNone(sources.get_inproceedings_by_id(99))


if __name__ == "__main__":
    unittest.main()
