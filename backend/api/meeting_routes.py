from fastapi import APIRouter, Depends, UploadFile, File, BackgroundTasks
from sqlalchemy.orm import Session
import uuid

from database.db import get_db
from models.meeting_model import DBMeeting, DBTranscript, DBTask, MeetingResponse, AnalyzeRequest, AnalyzeResponse
from utils.file_handler import save_upload_file_tmp, remove_file
from services.whisper_service import transcribe_audio
from services.summary_service import generate_summary
from services.task_extractor import extract_tasks

router = APIRouter()

@router.post("/analyze-meeting", response_model=AnalyzeResponse)
async def analyze_meeting(request: AnalyzeRequest):
    summary_data = generate_summary(request.transcript)
    tasks_data = extract_tasks(request.transcript)
    
    return {
        "topic": summary_data.get("topic", "General"),
        "key_points": summary_data.get("key_points", []),
        "tasks": tasks_data
    }

def process_meeting_pipeline(meeting_id: str, file_path: str, db: Session):
    try:
        # 1. Transcribe
        audio_data = transcribe_audio(file_path)
        
        # 2. Extract Data using LLM
        summary_data = generate_summary(audio_data["full_text"])
        tasks_data = extract_tasks(audio_data["full_text"])
        
        # 3. Save to Database
        meeting = db.query(DBMeeting).filter(DBMeeting.id == meeting_id).first()
        meeting.status = "completed"
        meeting.topic = summary_data.get("topic", "General")
        
        for t in audio_data["transcripts"]:
            db.add(DBTranscript(meeting_id=meeting_id, speaker=t["speaker"], timestamp=t["timestamp"], text=t["text"]))
            
        for task in tasks_data:
            db.add(DBTask(meeting_id=meeting_id, task=task["task"], assigned_to=task["assigned_to"]))
            
        db.commit()
    except Exception as e:
        meeting = db.query(DBMeeting).filter(DBMeeting.id == meeting_id).first()
        meeting.status = "failed"
        db.commit()
    finally:
        remove_file(file_path)

@router.post("/upload_meeting", response_model=MeetingResponse)
async def upload_meeting(background_tasks: BackgroundTasks, file: UploadFile = File(...), db: Session = Depends(get_db)):
    meeting_id = f"M{str(uuid.uuid4())[:8].upper()}"
    
    # Create meeting record
    new_meeting = DBMeeting(id=meeting_id, status="processing")
    db.add(new_meeting)
    db.commit()
    
    # Save file and start background processing
    file_path = save_upload_file_tmp(file, meeting_id)
    background_tasks.add_task(process_meeting_pipeline, meeting_id, file_path, db)
    
    return {"meeting_id": meeting_id, "status": "processing"}

@router.get("/meeting/{id}/summary")
def get_summary(id: str, db: Session = Depends(get_db)):
    meeting = db.query(DBMeeting).filter(DBMeeting.id == id).first()
    if not meeting:
        return {"error": "Meeting not found"}
    return {"topic": meeting.topic, "status": meeting.status}

@router.get("/meeting/{id}/tasks")
def get_tasks(id: str, db: Session = Depends(get_db)):
    tasks = db.query(DBTask).filter(DBTask.meeting_id == id).all()
    return [{"task": t.task, "assigned_to": t.assigned_to} for t in tasks]

@router.get("/meeting/{id}/transcript")
def get_transcript(id: str, db: Session = Depends(get_db)):
    transcripts = db.query(DBTranscript).filter(DBTranscript.meeting_id == id).all()
    return [{"speaker": t.speaker, "timestamp": t.timestamp, "text": t.text} for t in transcripts]