from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, desc
from typing import List, Optional
from datetime import datetime

from app.core.database import get_db
from app.models.post import Post, PostStatus, Platform
from app.schemas.post import (
    PostCreate,
    PostResponse,
    PostUpdate,
    PostStatusUpdate,
    GeneratePostRequest
)
from app.services.generator import content_generator

router = APIRouter()


@router.get("/", response_model=List[PostResponse])
async def get_posts(
    status: Optional[PostStatus] = None,
    platform: Optional[Platform] = None,
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db)
):
    """Get all posts with optional filtering"""
    
    query = select(Post)
    
    if status:
        query = query.where(Post.status == status)
    if platform:
        query = query.where(Post.platform == platform)
    
    query = query.order_by(desc(Post.created_at)).offset(skip).limit(limit)
    
    result = await db.execute(query)
    posts = result.scalars().all()
    
    return posts


@router.get("/{post_id}", response_model=PostResponse)
async def get_post(post_id: int, db: AsyncSession = Depends(get_db)):
    """Get a specific post by ID"""
    
    result = await db.execute(select(Post).where(Post.id == post_id))
    post = result.scalar_one_or_none()
    
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    
    return post


@router.post("/", response_model=PostResponse)
async def create_post(
    post_data: PostCreate,
    db: AsyncSession = Depends(get_db)
):
    """Create a new post manually"""
    
    post = Post(**post_data.model_dump())
    db.add(post)
    await db.commit()
    await db.refresh(post)
    
    return post


@router.post("/generate", response_model=List[PostResponse])
async def generate_posts(
    request: GeneratePostRequest,
    db: AsyncSession = Depends(get_db)
):
    """Generate AI-powered post drafts"""
    
    try:
        # Generate posts using AI
        generated_posts = await content_generator.generate_multiple_posts(
            platforms=request.platforms,
            topic=request.topic,
            variations_per_platform=request.num_variations
        )
        
        # Save generated posts as drafts
        created_posts = []
        for generated in generated_posts:
            post = Post(
                content=generated["content"],
                platform=generated["platform"],
                status=PostStatus.DRAFT,
                event_source=request.event_source or "manual_generation",
                prompt_used=generated.get("topic"),
                generation_model=generated.get("model")
            )
            db.add(post)
            created_posts.append(post)
        
        await db.commit()
        
        # Refresh all posts to get IDs
        for post in created_posts:
            await db.refresh(post)
        
        return created_posts
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to generate posts: {str(e)}")


@router.patch("/{post_id}", response_model=PostResponse)
async def update_post(
    post_id: int,
    post_update: PostUpdate,
    db: AsyncSession = Depends(get_db)
):
    """Update a post"""
    
    result = await db.execute(select(Post).where(Post.id == post_id))
    post = result.scalar_one_or_none()
    
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    
    # Update fields
    update_data = post_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(post, field, value)
    
    await db.commit()
    await db.refresh(post)
    
    return post


@router.patch("/{post_id}/status", response_model=PostResponse)
async def update_post_status(
    post_id: int,
    status_update: PostStatusUpdate,
    db: AsyncSession = Depends(get_db)
):
    """Update post status (approve, reject, etc.)"""
    
    result = await db.execute(select(Post).where(Post.id == post_id))
    post = result.scalar_one_or_none()
    
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    
    post.status = status_update.status
    
    # If approved and no scheduled time, set one
    if status_update.status == PostStatus.APPROVED and not post.scheduled_time:
        # Default to posting immediately (scheduler will pick it up)
        post.scheduled_time = datetime.utcnow()
    
    await db.commit()
    await db.refresh(post)
    
    return post


@router.delete("/{post_id}")
async def delete_post(post_id: int, db: AsyncSession = Depends(get_db)):
    """Delete a post"""
    
    result = await db.execute(select(Post).where(Post.id == post_id))
    post = result.scalar_one_or_none()
    
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    
    await db.delete(post)
    await db.commit()
    
    return {"message": "Post deleted successfully"}


@router.get("/stats/overview")
async def get_stats_overview(db: AsyncSession = Depends(get_db)):
    """Get overview statistics"""
    
    # Count by status
    result = await db.execute(
        select(Post.status, func.count(Post.id))
        .group_by(Post.status)
    )
    status_counts = dict(result.all())
    
    # Count by platform
    result = await db.execute(
        select(Post.platform, func.count(Post.id))
        .group_by(Post.platform)
    )
    platform_counts = dict(result.all())
    
    return {
        "status_counts": status_counts,
        "platform_counts": platform_counts,
        "total_posts": sum(status_counts.values())
    }
