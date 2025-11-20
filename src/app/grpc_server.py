
import asyncio
from grpc import aio

from src.pb import book_pb2_grpc

# import pb.book_pb2_grpc as book_pb2_grpc

from src.app.services.book_service import BookService
from src.app.database.connection import init_db_pool
from src.app.utils.logger import logger


async def serve():
    # Initialize DB Pool
    logger.info("Initializing DB Pool...")
    await init_db_pool()

    server = aio.server()
    book_pb2_grpc.add_BookServiceServicer_to_server(BookService(), server)

    server.add_insecure_port("0.0.0.0:50051")

    logger.info("Starting gRPC Async Server on port 50051...")
    await server.start()
    await server.wait_for_termination()


if __name__ == "__main__":
    asyncio.run(serve())
