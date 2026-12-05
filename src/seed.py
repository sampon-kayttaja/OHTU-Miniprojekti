from app import app

import sources

def insert_sample_book():
    author = "Martin, Robert"
    title = "Clean Code: A Handbook of Agile Software Craftsmanship"
    year = "2008"
    publisher = "Prentice Hall"
    sources.insert_book(author, title, year, publisher)

def insert_sample_article():
    author = "Allan Collins and John Seely Brown and Ann Holum"
    title = "Cognitive apprenticeship: making thinking visible"
    journal = "American Educator"
    year = "1991"
    volume = "6"
    pages = "38--46"
    article = (author, title, journal, year, volume, pages)
    sources.insert_article(article)

def insert_sample_inproceedings():
    author = "Vihavainen, Arto and Paksula, Matti and Luukkainen, Matti"
    title = "Extreme Apprenticeship Method in Teaching Programming for Beginners."
    year = "2011"
    booktitle = "SIGCSE '11: Proceedings of the 42nd SIGCSE technical symposium on Computer science education"
    inproceedings = (author, title, year, booktitle)
    sources.insert_inproceedings(inproceedings)

def insert_sample_misc():
    author = "Kent Beck and others"
    title = "Manifesto for Agile Software Development"
    year = "2001"
    url = "https://agilemanifesto.org/"
    urldate = "2026-12-05"
    misc = (author, title, year, url, urldate)
    sources.insert_misc(misc)

def main():
    with app.app_context():
        insert_sample_book()
        insert_sample_article()
        insert_sample_inproceedings()
        insert_sample_misc()

if __name__ == "__main__":
    main()
