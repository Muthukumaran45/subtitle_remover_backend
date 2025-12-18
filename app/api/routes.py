from fastapi import APIRouter, UploadFile, File
from fastapi.responses import FileResponse
import os
import uuid

from app.core.config import UPLOAD_DIR, OUTPUT_DIR
from app.services.video_service import remove_subtitles
from app.utils.file_utils import save_uploaded_file

router = APIRouter()

@router.post("/remove-subtitles")
async def remove_subtitles_api(file: UploadFile = File(...)):
    file_id = str(uuid.uuid4())

    input_path = os.path.join(UPLOAD_DIR, f"{file_id}.mp4")
    output_path = os.path.join(OUTPUT_DIR, f"{file_id}_clean.mp4")

    save_uploaded_file(file, input_path)

    remove_subtitles(input_path, output_path)

    return {
        "message": "Processing completed",
        "file_id": file_id
    }

@router.get("/download/{file_id}")
def download_video(file_id: str):
    path = os.path.join(OUTPUT_DIR, f"{file_id}_clean.mp4")
    return FileResponse(path, media_type="video/mp4", filename="output.mp4")
