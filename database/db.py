import aiosqlite 
from database import querles

path = "database/database.db"

async def init_db():
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(querles.table_products)
        await conn.commit()
        print("база данных создана")


async def add_product(name, price, description, photo):
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(querles.insert_product, (name, price, description, photo))
        await conn.commit()
        