from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd

app = FastAPI()

# Allow frontend (VERY IMPORTANT)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "GST Backend Running"}

@app.post("/upload/")
async def upload(files: list[UploadFile] = File(...)):
    results = []

    for file in files:
        df = pd.read_excel(file.file)
        results.append({
            "file": file.filename,
            "rows": len(df)
        })

    return {
        "message": "Files processed",
        "data": results
    }