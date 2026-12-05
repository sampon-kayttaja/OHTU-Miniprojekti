CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY,
    author TEXT NOT NULL,
    title TEXT NOT NULL,
    year TEXT,
    publisher TEXT
);

CREATE TABLE IF NOT EXISTS articles (
    id INTEGER PRIMARY KEY,
    author TEXT NOT NULL,
    title TEXT NOT NULL,
    journal TEXT NOT NULL,
    year TEXT NOT NULL,
    volume TEXT,
    pages TEXT
);

CREATE TABLE IF NOT EXISTS inproceedings (
    id INTEGER PRIMARY KEY,
    author TEXT NOT NULL,
    title TEXT NOT NULL,
    year TEXT NOT NULL,
    booktitle TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS misc (
    id INTEGER PRIMARY KEY,
    author TEXT NOT NULL,
    title TEXT NOT NULL,
    year TEXT,
    url TEXT NOT NULL,
    urldate TEXT NOT NULL
);
