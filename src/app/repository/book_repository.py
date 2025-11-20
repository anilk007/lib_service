from app.database.connection import get_pool

CREATE_BOOK_SQL = """
INSERT INTO books
    (title, author, isbn, publication_year, publisher, genre, total_copies, available_copies)
VALUES
    ($1, $2, $3, $4, $5, $6, $7, $7)
RETURNING book_id, title, author, isbn, publication_year, publisher, genre,
          total_copies, available_copies, created_at;
"""

async def create_book(data):
    pool = await get_pool()
    async with pool.acquire() as conn:
        return await conn.fetchrow(
            CREATE_BOOK_SQL,
            data["title"],
            data["author"],
            data["isbn"],
            data["publication_year"],
            data["publisher"],
            data["genre"],
            data["total_copies"],
        )
