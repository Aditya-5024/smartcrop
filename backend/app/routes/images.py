from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from fastapi.responses import JSONResponse
import uuid
import os
import aiofiles
from ..database import db

router = APIRouter(prefix="/api/v1/images", tags=["images"])

UPLOAD_DIR = "tmp/smartcrop_images"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/upload")
async def upload_image(
    user_id: str = Form(...), 
    farm_id: str = Form(...), 
    file: UploadFile = File(...)
):
    """Upload an image for smart crop analysis."""
    try:
        # Validate file type
        allowed_extensions = {'.jpg', '.jpeg', '.png', '.tiff', '.bmp', '.webp'}
        ext = os.path.splitext(file.filename)[1].lower()
        
        if ext not in allowed_extensions:
            raise HTTPException(status_code=400, detail="Invalid file type")
        
        # Generate unique filename
        file_name = f"{uuid.uuid4().hex}{ext}"
        file_path = os.path.join(UPLOAD_DIR, file_name)

        # Save file
        async with aiofiles.open(file_path, 'wb') as out:
            content = await file.read()
            await out.write(content)

        # Save to database
        image_doc = {
            "user_id": user_id,
            "farm_id": farm_id,
            "original_filename": file.filename,
            "local_uri": file_path,
            "file_size": len(content),
            "status": "queued"
        }
        
        result = await db.images.insert_one(image_doc)
        
        return JSONResponse({
            "image_id": str(result.inserted_id),
            "status": "queued",
            "message": "Image uploaded successfully"
        })
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/test")
async def test_endpoint():
    """Test endpoint."""
    return {"message": "Images router is working!"}