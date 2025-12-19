from fastapi import APIRouter, UploadFile, File
import shutil
import os
import uuid
from pathlib import Path

router = APIRouter()

# Use absolute path for uploads directory
BASE_DIR = Path(__file__).resolve().parent.parent.parent
UPLOAD_DIR = BASE_DIR / "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/upload/file", tags=["上传"])
async def upload_file(file: UploadFile = File(...)):
    try:
        # Generate unique filename
        file_extension = Path(file.filename).suffix
        if not file_extension:
            file_extension = ".mp4" # Default fallback
            
        new_filename = f"{uuid.uuid4()}{file_extension}"
        file_path = os.path.join(UPLOAD_DIR, new_filename)
        
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
            
        return {
            "success": True,
            "data": {
                "url": f"/static/{new_filename}",
                "filename": new_filename
            }
        }
    except Exception as e:
        return {"success": False, "message": str(e)}
