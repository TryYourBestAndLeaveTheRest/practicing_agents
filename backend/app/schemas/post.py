from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, Dict, Any
from app.models.post import PostStatus, Platform


class PostBase(BaseModel):
    content: str = Field(..., min_length=1, max_length=5000)
    image_url: Optional[str] = None
    platform: Platform
    scheduled_time: Optional[datetime] = None
    event_source: Optional[str] = None


class PostCreate(PostBase):
    pass


class PostUpdate(BaseModel):
    content: Optional[str] = Field(None, min_length=1, max_length=5000)
    image_url: Optional[str] = None
    status: Optional[PostStatus] = None
    scheduled_time: Optional[datetime] = None


class PostResponse(PostBase):
    id: int
    status: PostStatus
    posted_time: Optional[datetime] = None
    created_at: datetime
    updated_at: Optional[datetime] = None
    engagement_data: Optional[Dict[str, Any]] = None
    error_message: Optional[str] = None
    prompt_used: Optional[str] = None
    generation_model: Optional[str] = None
    
    class Config:
        from_attributes = True


class PostStatusUpdate(BaseModel):
    status: PostStatus


class GeneratePostRequest(BaseModel):
    topic: Optional[str] = None
    event_source: Optional[str] = None
    platforms: list[Platform] = Field(default_factory=lambda: [Platform.TWITTER])
    num_variations: int = Field(default=3, ge=1, le=10)
