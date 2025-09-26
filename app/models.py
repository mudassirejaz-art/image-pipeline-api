from sqlalchemy import Column, Integer, String, DateTime, Enum
from sqlalchemy.ext.declarative import declarative_base
from enum import Enum as PyEnum
from datetime import datetime

Base = declarative_base()

class JobStatus(PyEnum):
    queued = "queued"
    processing = "processing"
    done = "done"
    failed = "failed"

class Image(Base):
    __tablename__ = "images"

    id = Column(Integer, primary_key=True)
    original_filename = Column(String, nullable=False)
    stored_original = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True)
    image_id = Column(Integer, nullable=False)
    status = Column(Enum(JobStatus), default=JobStatus.queued)
    error = Column(String, nullable=True)
    progress = Column(Integer, default=0)
    retry_count = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
