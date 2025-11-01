from sqlalchemy import Column, Integer, String, Text, Boolean, JSON
from sqlalchemy.sql import func
from app.core.database import Base


class AppSettings(Base):
    __tablename__ = "settings"
    
    id = Column(Integer, primary_key=True, index=True)
    key = Column(String(100), unique=True, nullable=False, index=True)
    value = Column(Text, nullable=True)
    value_json = Column(JSON, nullable=True)
    description = Column(Text, nullable=True)
    is_active = Column(Boolean, default=True)
    
    # Examples of settings keys:
    # - "posting_frequency" : {"twitter": 3, "linkedin": 1} per day
    # - "prompt_template_twitter" : "Create an engaging tweet about {topic}..."
    # - "auto_generate_enabled" : true/false
    # - "platforms_enabled" : ["twitter", "linkedin"]
