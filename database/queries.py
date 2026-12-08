table_products = """ 
 CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    price INTEGER,
    description TEXT,
    photo TEXT 
 )
"""


insert_products = "INSERT INTO products (name, price, description, photo) VALUES (?, ?, ?, ?)"




table_movies = """
CREATE TABLE IF NOT EXISTS movies (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    genre TEXT,
    rating INTEGER
)
"""

insert_movie = """
INSERT INTO movies (name, genre, rating)
VALUES (?, ?, ?)
"""