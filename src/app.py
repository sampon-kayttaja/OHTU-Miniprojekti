from flask import Flask, render_template, redirect, request

import sources

app = Flask(__name__)

@app.route("/")
def index():
    books = sources.get_all_books()
    articles = sources.get_all_articles()
    inproceedings = sources.get_all_inproceedings()
    misc = sources.get_all_misc()
    return render_template("index.html", books=books, articles=articles,
                            inproceedings=inproceedings, misc=misc)

@app.route("/new_book")
def new_book():
    return render_template("new_book.html")

@app.route("/new_article")
def new_article():
    return render_template("new_article.html")

@app.route("/new_inproceedings")
def new_inproceedings():
    return render_template("new_inproceedings.html")

@app.route("/new_misc")
def new_misc():
    return render_template("new_misc.html")

@app.route("/send_book", methods=["POST"])
def send_book():
    author = request.form.get("author")
    title = request.form.get("title")
    year = request.form.get("year")
    publisher = request.form.get("publisher")

    sources.insert_book(author, title, year, publisher)

    return redirect("/")

@app.route("/send_article", methods=["POST"])
def send_article():
    author = request.form.get("author")
    title = request.form.get("title")
    journal = request.form.get("journal")
    year = request.form.get("year")
    volume = request.form.get("volume")
    pages = request.form.get("pages")
    article = (author, title, journal, year, volume, pages)

    sources.insert_article(article)

    return redirect("/")

@app.route("/send_inproceedings", methods=["POST"])
def send_inproceedings():
    author = request.form.get("author")
    title = request.form.get("title")
    year = request.form.get("year")
    booktitle = request.form.get("booktitle")
    inproceedings = (author, title, year, booktitle)

    sources.insert_inproceedings(inproceedings)

    return redirect("/")

@app.route("/send_misc", methods=["POST"])
def send_misc():
    author = request.form.get("author")
    title = request.form.get("title")
    year = request.form.get("year")
    url = request.form.get("url")
    urldate = request.form.get("urldate")
    misc = (author, title, year, url, urldate)

    sources.insert_misc(misc)

    return redirect("/")

@app.route("/all_sources")
def all_sources():
    books = sources.get_all_books()
    articles = sources.get_all_articles()
    inproceedings = sources.get_all_inproceedings()
    misc = sources.get_all_misc()
    return render_template("all_sources.html", books=books, articles=articles,
                            inproceedings=inproceedings, misc=misc)

@app.route("/filter_sources", methods=["POST"])
def filter_sources():
    author = request.form.get("author", "").strip() or None
    title = request.form.get("title", "").strip() or None

    books = sources.get_all_books(author=author, title=title)
    articles = sources.get_all_articles(author=author, title=title)
    inproceedings = sources.get_all_inproceedings(author=author, title=title)
    misc = sources.get_all_misc(author=author, title=title)
    return render_template("all_sources.html", books=books, articles=articles,
                            inproceedings=inproceedings, misc=misc,
                            author=author, title=title)

@app.route("/book/<int:book_id>")
def view_book(book_id):
    book = sources.get_book_by_id(book_id)
    return render_template("book.html", book=book)

@app.route("/article/<int:article_id>")
def view_article(article_id):
    article = sources.get_article_by_id(article_id)
    return render_template("article.html", article=article)

@app.route("/inproceedings/<int:inproceedings_id>")
def view_inproceedings(inproceedings_id):
    inproceedings = sources.get_inproceedings_by_id(inproceedings_id)
    return render_template("inproceedings.html", inproceedings=inproceedings)

@app.route("/misc/<int:misc_id>")
def view_misc(misc_id):
    misc = sources.get_misc_by_id(misc_id)
    return render_template("misc.html", misc=misc)

@app.route("/bibtex_export")
def export_all():
    books = sources.get_all_books()
    articles = sources.get_all_articles()
    inproceedings = sources.get_all_inproceedings()
    misc = sources.get_all_misc()
    data = (books, articles, inproceedings, misc)
    return render_template("/bibtex_export.html", data=data)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
