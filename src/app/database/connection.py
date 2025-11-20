import asyncpg
from app.config.settings import DATABASE_URL

pool = None

async def init_db_pool():
    global pool
    if pool is None:
        pool = await asyncpg.create_pool(DATABASE_URL, min_size=1, max_size=10)
    return pool

async def get_pool():
    return pool
