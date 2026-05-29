#---Q2----#
from logging import exception

from db import run_update_query

run_update_query(""" DROP TABLE IF EXISTS authors """)
run_update_query(""" DROP TABLE IF EXISTS books """)


run_update_query("""
  CREATE TABLE authors (
    id INTEGER  PRIMARY KEY,
    name TEXT NOT NULL,
    country TEXT
  );
""")

run_update_query("""
CREATE TABLE books (
        id INTEGER PRIMARY KEY,
        title TEXT NOT NULL,
        author_id INTEGER,
        year INTEGER NOT NULL,
        FOREIGN KEY(author_id) REFERENCES authors(id)
);
""")

#---Q3----#

run_update_query("INSERT INTO authors (id, name, country) VALUES (?, ?, ?)",(1, 'George Orwell','UK'))
run_update_query("INSERT INTO authors (id, name, country) VALUES (?, ?, ?)",(2, 'Gabriel García Márquez', 'Colombia'))
run_update_query("INSERT INTO authors (id, name, country) VALUES (?, ?, ?)",(3, 'Haruki Murakami','Japan'))

run_update_query("INSERT INTO books (id,title,author_id,year) VALUES (?,?,?,?)",(1, '1984',1, 1949))
run_update_query("INSERT INTO books (id,title,author_id,year) VALUES (?,?,?,?)",(2, 'Animal Farm',1, 1945))
run_update_query("INSERT INTO books (id,title,author_id,year) VALUES (?,?,?,?)",(3, 'One Hundred Years of Solitude', 2, 1967))
run_update_query("INSERT INTO books (id,title,author_id,year) VALUES (?,?,?,?)",(4, 'Norwegian Wood',3, 1987))

#---Q4----#
from db import run_update_query,run_query_select
books= run_query_select ("select * from books")
for row in books:
    print(row["title"])

#---Q5----#
from db import run_query_select
books= run_query_select ("select * from books where year > 1960")
for row in books:
    print(row["title"])

#-----Q6-----#
from db import run_query_select

rows= run_query_select ("""
SELECT books.title,authors.name
FROM books
INNER JOIN authors ON books.author_id = authors.id
""")
for row in rows:
    print(f"{row['title']}-{row['name']}")

#-----Q7-----#
from db import run_update_query

try:
    id= int(input("Enter a book id: "))
    title= input("Enter a book title: ")
    author_id= int(input("Enter a author_id: "))
    year= int(input("Enter a year: "))

    run_update_query("INSERT INTO books (id,title,author_id,year) VALUES (?,?,?,?)",(id,title,author_id,year))

    print("book added successfully!")

except exception as e:
    print("Errow:",e)


