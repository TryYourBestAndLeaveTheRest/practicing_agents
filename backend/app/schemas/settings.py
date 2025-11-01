from pydantic import BaseModel
from typing import Optional, Any


class SettingBase(BaseModel):
    key: str
    value: Optional[str] = None
    value_json: Optional[Any] = None
    description: Optional[str] = None
    is_active: bool = True


class SettingCreate(SettingBase):
    pass


class SettingUpdate(BaseModel):
    value: Optional[str] = None
    value_json: Optional[Any] = None
    description: Optional[str] = None
    is_active: Optional[bool] = None


class SettingResponse(SettingBase):
    id: int
    
    class Config:
        from_attributes = True
