from sqlalchemy import Column, String, Integer, ForeignKey, Text
from sqlalchemy.orm import relationship
from database.db import Base
from pydantic import BaseModel
from typing import List, Optional

# --- SQLAlchemy DB Models ---

class DBMeeting(Base):
    __tablename__ = "meetings"
    id = Column(String, primary_key=True, index=True)
    status = Column(String, default="processing")
    topic = Column(String, nullable=True)
    
    transcripts = relationship("DBTranscript", back_populates="meeting")
    tasks = relationship("DBTask", back_populates="meeting")

class DBTranscript(Base):
    __tablename__ = "transcripts"
    id = Column(Integer, primary_key=True, index=True)
    meeting_id = Column(String, ForeignKey("meetings.id"))
    speaker = Column(String)
    timestamp = Column(String)
    text = Column(Text)
    
    meeting = relationship("DBMeeting", back_populates="transcripts")

class DBTask(Base):
    __tablename__ = "tasks"
    id = Column(Integer, primary_key=True, index=True)
    meeting_id = Column(String, ForeignKey("meetings.id"))
    task = Column(String)
    assigned_to = Column(String)
    
    meeting = relationship("DBMeeting", back_populates="tasks")

# --- Pydantic API Schemas ---

class TaskSchema(BaseModel):
    task: str
    assigned_to: str

class TranscriptSchema(BaseModel):
    speaker: str
    timestamp: str
    text: str

class MeetingResponse(BaseModel):
    meeting_id: str
    status: str

class AnalyzeRequest(BaseModel):
    transcript: str

class AnalyzeResponse(BaseModel):
    topic: str
    key_points: List[str]
    tasks: List[TaskSchema]