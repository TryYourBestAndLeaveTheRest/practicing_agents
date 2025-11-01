from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List

from app.core.database import get_db
from app.models.settings import AppSettings
from app.schemas.settings import SettingCreate, SettingResponse, SettingUpdate

router = APIRouter()


@router.get("/", response_model=List[SettingResponse])
async def get_all_settings(db: AsyncSession = Depends(get_db)):
    """Get all settings"""
    
    result = await db.execute(select(AppSettings))
    settings = result.scalars().all()
    
    return settings


@router.get("/{key}", response_model=SettingResponse)
async def get_setting(key: str, db: AsyncSession = Depends(get_db)):
    """Get a specific setting by key"""
    
    result = await db.execute(select(AppSettings).where(AppSettings.key == key))
    setting = result.scalar_one_or_none()
    
    if not setting:
        raise HTTPException(status_code=404, detail="Setting not found")
    
    return setting


@router.post("/", response_model=SettingResponse)
async def create_setting(
    setting_data: SettingCreate,
    db: AsyncSession = Depends(get_db)
):
    """Create a new setting"""
    
    # Check if key already exists
    result = await db.execute(
        select(AppSettings).where(AppSettings.key == setting_data.key)
    )
    existing = result.scalar_one_or_none()
    
    if existing:
        raise HTTPException(status_code=400, detail="Setting with this key already exists")
    
    setting = AppSettings(**setting_data.model_dump())
    db.add(setting)
    await db.commit()
    await db.refresh(setting)
    
    return setting


@router.patch("/{key}", response_model=SettingResponse)
async def update_setting(
    key: str,
    setting_update: SettingUpdate,
    db: AsyncSession = Depends(get_db)
):
    """Update a setting"""
    
    result = await db.execute(select(AppSettings).where(AppSettings.key == key))
    setting = result.scalar_one_or_none()
    
    if not setting:
        raise HTTPException(status_code=404, detail="Setting not found")
    
    update_data = setting_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(setting, field, value)
    
    await db.commit()
    await db.refresh(setting)
    
    return setting


@router.delete("/{key}")
async def delete_setting(key: str, db: AsyncSession = Depends(get_db)):
    """Delete a setting"""
    
    result = await db.execute(select(AppSettings).where(AppSettings.key == key))
    setting = result.scalar_one_or_none()
    
    if not setting:
        raise HTTPException(status_code=404, detail="Setting not found")
    
    await db.delete(setting)
    await db.commit()
    
    return {"message": "Setting deleted successfully"}
