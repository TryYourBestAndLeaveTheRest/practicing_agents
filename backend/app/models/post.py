from sqlalchemy import Column, Integer, String, Text, DateTime, Enum as SQLEnum, JSON
from sqlalchemy.sql import func
import enum
from app.core.database import Base


class PostStatus(str, enum.Enum):
    DRAFT = "draft"
    APPROVED = "approved"
    POSTED = "posted"
    REJECTED = "rejected"


class Platform(str, enum.Enum):
    TWITTER = "twitter"
    INSTAGRAM = "instagram"
    LINKEDIN = "linkedin"
    FACEBOOK = "facebook"


class Post(Base):
    __tablename__ = "posts"
    
    id = Column(Integer, primary_key=True, index=True)
    content = Column(Text, nullable=False)
    image_url = Column(String(500), nullable=True)
    platform = Column(SQLEnum(Platform), nullable=False)
    status = Column(SQLEnum(PostStatus), default=PostStatus.DRAFT, nullable=False)
    scheduled_time = Column(DateTime(timezone=True), nullable=True)
    posted_time = Column(DateTime(timezone=True), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Metadata
    event_source = Column(String(200), nullable=True)  # Where this content idea came from
    engagement_data = Column(JSON, nullable=True)  # Likes, comments, shares, etc.
    error_message = Column(Text, nullable=True)  # If posting failed
    
    # AI Generation metadata
    prompt_used = Column(Text, nullable=True)
    generation_model = Column(String(100), nullable=True)
