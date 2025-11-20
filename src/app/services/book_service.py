import pb.book_pb2 as book_pb2
import pb.book_pb2_grpc as book_pb2_grpc
from app.repository.book_repository import create_book


class BookService(book_pb2_grpc.BookServiceServicer):

    async def CreateBook(self, request, context):

        try:
            # prepare values for repository
            data = {
                "title": request.title,
                "author": request.author,
                "isbn": request.isbn or None,
                "publication_year": request.publication_year or None,
                "publisher": request.publisher or None,
                "genre": request.genre or None,
                "total_copies": request.total_copies if request.total_copies > 0 else 1,
            }

            row = await create_book(data)

            return book_pb2.CreateBookResponse(
                book_id=row["book_id"],
                title=row["title"],
                author=row["author"],
                isbn=row["isbn"] or "",
                publication_year=row["publication_year"] or 0,
                publisher=row["publisher"] or "",
                genre=row["genre"] or "",
                total_copies=row["total_copies"],
                available_copies=row["available_copies"],
                created_at=row["created_at"].isoformat(),
                error=""
            )

        except Exception as e:
            return book_pb2.CreateBookResponse(error=str(e))
