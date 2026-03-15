from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
import redis
from rq import Queue
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500"],  # allow your frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

redis_conn = redis.Redis()

queue = Queue(connection=redis_conn)

class DownloadRequest(BaseModel):
    url:str

@app.post("/download")
def download_file(request:DownloadRequest):
    job = queue.enqueue("backend.worker.download_file", request.url)    
    return {"job_id":job.id}

@app.get("/")
def serve_home():
    return FileResponse("../frontend/index.html")

