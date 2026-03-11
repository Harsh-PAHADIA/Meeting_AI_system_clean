import os
import shutil
from fastapi import UploadFile

def save_upload_file_tmp(upload_file: UploadFile, meeting_id: str) -> str:
    temp_dir = "./temp_audio"
    os.makedirs(temp_dir, exist_ok=True)
    
    file_path = os.path.join(temp_dir, f"{meeting_id}_{upload_file.filename}")
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(upload_file.file, buffer)
    return file_path

def remove_file(file_path: str):
    if os.path.exists(file_path):
        os.remove(file_path)