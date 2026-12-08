import aiosqlite 
from database import queries

path_db = "database/database.db"

async def init_db():
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(queries.table_products)
        await conn.commit()
        print("база данных создана")


async def add_product(name, price, description, photo):
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(queries.insert_product, (name, price, description, photo))
        await conn.commit()



async def create_movie_table():
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(queries.table_movies)
        await conn.commit()
        print("Таблица фильмов создана")

async def add_movie(name, genre, rating):
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(
            queries.insert_movie,
            (name, genre, rating)
        )
        await conn.commit()