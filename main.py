import json
import re
import psycopg2

with open(r"C:\Users\Xuwa\Downloads\task1_d.json", "r", encoding="utf-8") as f:
    raw = f.read()
fixed = re.sub(r':(\w+)=>', r'"\1":', raw)
fixed = fixed.replace('=>', ':')
data = json.loads(fixed)
print(data)

conn = psycopg2.connect(
    host='localhost',
    database='postgres',
    user='postgres',
    password='1405',
)
cur = conn.cursor()

cur.execute("""
DROP TABLE IF EXISTS books;

CREATE TABLE books (
    id TEXT,
    title TEXT,
    author TEXT,
    genre TEXT,
    publisher TEXT,
    year INT,
    price TEXT
);
""")

conn.commit()

for i, book in enumerate(data):
    cur.execute("""
        INSERT INTO books (id, title, author, genre, publisher, year, price)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """, (
        book.get('id'),
        book.get('title'),
        book.get('author'),
        book.get('genre'),
        book.get('publisher'),
        book.get('year'),
        book.get('price')
    ))
    if i % 1000 == 0:
        conn.commit()

conn.commit()