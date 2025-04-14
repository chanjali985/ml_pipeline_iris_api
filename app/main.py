from fastapi import FastAPI, Request
from app.routes.iris import router as iris_router 
import time
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

app = FastAPI()

@app.middleware("http")
async def log_requests(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    formatted_process_time = "{0:.4f}".format(process_time)
    log_details = f"{request.method} {request.url.path} - Status: {response.status_code} - Duration: {formatted_process_time}s"
    logging.info(log_details)
    return response

app.include_router(iris_router, prefix="/iris")  
