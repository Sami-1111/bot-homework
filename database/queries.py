table_products = """
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        price INTEGER,
        photo TEXT,
        product_id INTEGER NOT NULL
    ) 
"""

insert_product = "INSERT INTO products (name, price, photo, product_id) VALUES (?, ?, ?, ?)"


table_products_detail = """
    CREATE TABLE IF NOT EXISTS products_detail (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        category TEXT,
        description TEXT,
        product_id INTEGER NOT NULL
    )
"""

insert_product_detail = 'INSERT INTO products_detail (category, description, product_id) VALUES (?, ?, ?)'


get_products = """
SELECT name, price, description, category, pr.product_id, pr.photo 
FROM products pr
INNER JOIN products_detail prd on pr.product_id = prd.product_id;
"""

update_product = 'UPDATE {table} SET {field} = ? WHERE product_id = ?'


table_movies = """
CREATE TABLE IF NOT EXISTS movies (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    genre TEXT
)
"""

insert_movie = """
INSERT INTO movies (name, genre)
VALUES (?, ?)
"""

table_movie_details = """
CREATE TABLE IF NOT EXISTS movie_details (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    description TEXT,
    rating INTEGER,
    movie_id INTEGER NOT NULL
)
"""

insert_movie_detail = """
INSERT INTO movie_details (description, rating, movie_id)
VALUES (?, ?, ?)
"""

get_movies = """
SELECT 
    movies.id,
    movies.name,
    movies.genre,
    movie_details.description,
    movie_details.rating
FROM movies
INNER JOIN movie_details
ON movies.id = movie_details.movie_id
"""


delete_product = """
DELETE FROM products
WHERE product_id = ?
"""

delete_product_detail = """
DELETE FROM products_detail
WHERE product_id = ?
"""



table_staff = """
CREATE TABLE IF NOT EXISTS staff (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL UNIQUE,
    full_name TEXT,
    added_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
"""

insert_staff = "INSERT INTO staff (user_id, full_name) VALUES (?, ?)"

check_staff = "SELECT * FROM staff WHERE user_id = ?" 


get_staff_list = "SELECT user_id, full_name FROM staff" 

