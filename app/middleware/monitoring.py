# import time
# import logging
# from starlette.middleware.base import BaseHTTPMiddleware
# from starlette.requests import Request

# class MonitoringMiddleware(BaseHTTPMiddleware):
#     async def dispatch(self, request: Request, call_next):
#         start_time = time.time()

#         # Process the request
#         response = await call_next(request)

#         duration = time.time() - start_time
#         logging.info(
#             f"{request.method} {request.url.path} - Status: {response.status_code} - Duration: {duration:.4f}s"
#         )

#         return response
