import aiosqlite 
from database import queries

path_db = "database/database.db"

async def init_db():
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(queries.table_movies)
        await conn.execute(queries.table_movie_details)
        await conn.commit()
        print("База данных создана")


async def add_product(name, price, description, photo):
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(queries.insert_product, (name, price, description, photo))
        await conn.commit()



async def add_movie(name, genre):
    async with aiosqlite.connect(path_db) as conn:
        cursor = await conn.execute(
            queries.insert_movie,
            (name, genre)
        )
        movie_id = cursor.lastrowid
        await conn.commit()
        return movie_id


async def update_product_db(field, value, product_id):
    if field in ['name', 'price']:
        table = 'products'
    elif field in ['description', 'category']:
        table = 'products_detail'
    else:
        # print('Нет таблицы для вашего поля ' + field)
        print(f'Нет таблицы для вашего поля {field}')
        return

    query = queries.update_product.format(table=table, field=field)

    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(query, (value, product_id))
        await conn.commit()

async def add_movie_detail(description, rating, movie_id):
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(
            queries.insert_movie_detail,
            (description, rating, movie_id)
        )
        await conn.commit()


async def get_movies():
    async with aiosqlite.connect(path_db) as conn:
        cursor = await conn.execute(queries.get_movies)
        movies = await cursor.fetchall()
        return movies

async def delete_product_db(product_id):
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(queries.delete_product, (product_id,))
        await conn.execute(queries.delete_product_detail, (product_id,))
        await conn.commit()