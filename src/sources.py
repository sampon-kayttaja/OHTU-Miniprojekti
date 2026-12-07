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

def insert_inproceedings(inproceedings):

    db_helper.execute(
        """INSERT INTO inproceedings (author, title, year, booktitle)
        VALUES (?, ?, ?, ?)""",
        (inproceedings[0], inproceedings[1], inproceedings[2], inproceedings[3])
    )

def insert_misc(misc):

    db_helper.execute(
        """INSERT INTO misc (author, title, year, url, urldate)
        VALUES (?, ?, ?, ?, ?)""",
        (misc[0], misc[1], misc[2], misc[3], misc[4])
    )

def get_all_books(author=None, title=None):
    book_list = []
    query = "SELECT id, author, title, year, publisher FROM books"
    if author and title:
        query += " WHERE author LIKE ? AND title LIKE ?"
        books = db_helper.query(query, (f"%{author}%", f"%{title}%"))
    elif author:
        query += " WHERE author LIKE ?"
        books = db_helper.query(query, (f"%{author}%",))
    elif title:
        query += " WHERE title LIKE ?"
        books = db_helper.query(query, (f"%{title}%",))
    else:
        books = db_helper.query(query)

    for book in books:
        book_list.append(
            {
                "id": book[0],
                "author": book[1],
                "title": book[2],
                "year": book[3],
                "publisher": book[4],
            }
        )
    return book_list

def get_all_articles(author=None, title=None):
    article_list = []
    query = "SELECT id, author, title, journal, year, volume, pages FROM articles"
    if author and title:
        query += " WHERE author LIKE ? AND title LIKE ?"
        articles = db_helper.query(query, (f"%{author}%", f"%{title}%"))
    elif author:
        query += " WHERE author LIKE ?"
        articles = db_helper.query(query, (f"%{author}%",))
    elif title:
        query += " WHERE title LIKE ?"
        articles = db_helper.query(query, (f"%{title}%",))
    else:
        articles = db_helper.query(query)

    for article in articles:
        article_list.append(
            {
                "id": article[0],
                "author": article[1],
                "title": article[2],
                "journal": article[3],
                "year": article[4],
                "volume": article[5],
                "pages": article[6]
            }
        )
    return article_list

def get_all_inproceedings(author=None, title=None):
    inproceedings_list = []
    query = "SELECT id, author, title, year, booktitle FROM inproceedings"
    if author and title:
        query += " WHERE author LIKE ? AND title LIKE ?"
        inproceedings = db_helper.query(query, (f"%{author}%", f"%{title}%"))
    elif author:
        query += " WHERE author LIKE ?"
        inproceedings = db_helper.query(query, (f"%{author}%",))
    elif title:
        query += " WHERE title LIKE ?"
        inproceedings = db_helper.query(query, (f"%{title}%",))
    else:
        inproceedings = db_helper.query(query)
    for instance in inproceedings:
        inproceedings_list.append(
            {
                "id": instance[0],
                "author": instance[1],
                "title": instance[2],
                "year": instance[3],
                "booktitle": instance[4]
            }
        )
    return inproceedings_list

def get_all_misc(author=None, title=None):
    misc_list = []
    query = "SELECT id, author, title, year, url, urldate FROM misc"
    if author and title:
        query += " WHERE author LIKE ? AND title LIKE ?"
        misc = db_helper.query(query, (f"%{author}%", f"%{title}%"))
    elif author:
        query += " WHERE author LIKE ?"
        misc = db_helper.query(query, (f"%{author}%",))
    elif title:
        query += " WHERE title LIKE ?"
        misc = db_helper.query(query, (f"%{title}%",))
    else:
        misc = db_helper.query(query)
    for instance in misc:
        misc_list.append(
            {
                "id": instance[0],
                "author": instance[1],
                "title": instance[2],
                "year": instance[3],
                "url": instance[4],
                "urldate": instance[5]
            }
        )
    return misc_list

def get_book_by_id(book_id):
    book = db_helper.query("""SELECT id, author, title, year, publisher
                           FROM books WHERE id = ?""", (book_id,))
    if book:
        return {
            "id": book[0][0],
            "author": book[0][1],
            "title": book[0][2],
            "year": book[0][3],
            "publisher": book[0][4]
        }
    return None

def get_article_by_id(article_id):
    article = db_helper.query("""SELECT id, author, title, journal, year, volume, pages
                              FROM articles WHERE id = ?""", (article_id,))
    if article:
        return {
            "id": article[0][0],
            "author": article[0][1],
            "title": article[0][2],
            "journal": article[0][3],
            "year": article[0][4],
            "volume": article[0][5],
            "pages": article[0][6]
        }
    return None

def get_inproceedings_by_id(inproceedings_id):
    inproceedings = db_helper.query("""SELECT id, author, title, year, booktitle
                              FROM inproceedings WHERE id = ?""", (inproceedings_id,))
    if inproceedings:
        return {
            "id": inproceedings[0][0],
            "author": inproceedings[0][1],
            "title": inproceedings[0][2],
            "year": inproceedings[0][3],
            "booktitle": inproceedings[0][4]
        }
    return None

def get_misc_by_id(misc_id):
    misc = db_helper.query("""SELECT id, author, title, year, url, urldate
                              FROM misc WHERE id = ?""", (misc_id,))
    if misc:
        return {
            "id": misc[0][0],
            "author": misc[0][1],
            "title": misc[0][2],
            "year": misc[0][3],
            "url": misc[0][4],
            "urldate": misc[0][5]
        }
    return None
