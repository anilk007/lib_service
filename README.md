grpc_server.py is giving below error :

 py -m src.app.grpc_server                                                              
Traceback (most recent call last):
  File "<frozen runpy>", line 198, in _run_module_as_main
  File "<frozen runpy>", line 88, in _run_code
  File "C:\anil\training\python\python-projects\lib_service\src\app\grpc_server.py", line 5, in <module>
    from src.pb import book_pb2_grpc
  File "C:\anil\training\python\python-projects\lib_service\src\pb\book_pb2_grpc.py", line 6, in <module>
    import book_pb2 as book__pb2
ModuleNotFoundError: No module named 'book_pb2'