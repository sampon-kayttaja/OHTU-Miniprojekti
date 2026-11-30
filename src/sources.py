import db_helper

def insert_book(author, title, year, publisher):

    db_helper.execute(
        "INSERT INTO books (author, title, year, publisher) VALUES (?, ?, ?, ?)",
        (author, title, year, publisher),
    )

def insert_article(article):

    db_helper.execute(
        """INSERT INTO articles (author, title, journal, year, volume, pages)
        VALUES (?, ?, ?, ?, ?, ?)""",
        (article[0], article[1], article[2], article[3], article[4], article[5])
    )

def get_all_books():
    book_list = []
    books = db_helper.query("SELECT * FROM books")
    for book in books:
        book_list.append(
            {
                "author": book[1],
                "title": book[2],
                "year": book[3],
                "publisher": book[4],
            }
        )
    return book_list

def get_all_articles():
    article_list = []
    articles = db_helper.query("""SELECT author, title, journal, year, volume, pages
                               FROM articles""")
    for article in articles:
        article_list.append(
            {
                "author": article[0],
                "title": article[1],
                "journal": article[2],
                "year": article[3],
                "volume": article[4],
                "pages": article[5]
            }
        )
    return article_list
