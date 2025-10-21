from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import uuid
import os
import aiofiles

app = FastAPI(title="SmartCrop API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = "tmp/smartcrop_images"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.get("/")
async def root():
    return {"message": "SmartCrop API is running!", "docs": "/docs"}

@app.get("/api/v1/images/test")
async def test():
    return {"message": "Images endpoint working!"}

@app.post("/api/v1/images/upload")
async def upload_image(user_id: str = Form(...), farm_id: str = Form(...), file: UploadFile = File(...)):
    # Simple file upload without database
    ext = os.path.splitext(file.filename)[1]
    filename = f"{uuid.uuid4().hex}{ext}"
    filepath = os.path.join(UPLOAD_DIR, filename)
    
    async with aiofiles.open(filepath, 'wb') as out:
        content = await file.read()
        await out.write(content)
    
    return {"message": "File uploaded", "filename": filename, "user_id": user_id, "farm_id": farm_id}