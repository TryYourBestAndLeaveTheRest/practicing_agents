from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from datetime import datetime, timedelta

from app.core.database import get_db
from app.models.post import Post, PostStatus

router = APIRouter()


@router.get("/engagement")
async def get_engagement_stats(db: AsyncSession = Depends(get_db)):
    """Get engagement statistics from posted content"""
    
    result = await db.execute(
        select(Post)
        .where(Post.status == PostStatus.POSTED)
        .where(Post.engagement_data.isnot(None))
    )
    
    posts = result.scalars().all()
    
    # Aggregate engagement data
    total_likes = 0
    total_shares = 0
    total_comments = 0
    
    platform_breakdown = {}
    
    for post in posts:
        if post.engagement_data:
            # This is simplified - actual engagement data structure varies by platform
            likes = post.engagement_data.get('likes', 0)
            shares = post.engagement_data.get('shares', 0)
            comments = post.engagement_data.get('comments', 0)
            
            total_likes += likes
            total_shares += shares
            total_comments += comments
            
            platform = post.platform.value
            if platform not in platform_breakdown:
                platform_breakdown[platform] = {
                    'posts': 0,
                    'likes': 0,
                    'shares': 0,
                    'comments': 0
                }
            
            platform_breakdown[platform]['posts'] += 1
            platform_breakdown[platform]['likes'] += likes
            platform_breakdown[platform]['shares'] += shares
            platform_breakdown[platform]['comments'] += comments
    
    return {
        "total": {
            "likes": total_likes,
            "shares": total_shares,
            "comments": total_comments,
            "posts": len(posts)
        },
        "by_platform": platform_breakdown
    }


@router.get("/performance")
async def get_performance_metrics(
    days: int = 30,
    db: AsyncSession = Depends(get_db)
):
    """Get posting performance metrics over time"""
    
    start_date = datetime.utcnow() - timedelta(days=days)
    
    result = await db.execute(
        select(
            func.date(Post.posted_time).label('date'),
            Post.platform,
            func.count(Post.id).label('count')
        )
        .where(Post.status == PostStatus.POSTED)
        .where(Post.posted_time >= start_date)
        .group_by(func.date(Post.posted_time), Post.platform)
        .order_by(func.date(Post.posted_time))
    )
    
    performance_data = result.all()
    
    # Format for frontend
    formatted_data = []
    for row in performance_data:
        formatted_data.append({
            "date": str(row.date),
            "platform": row.platform.value,
            "posts_count": row.count
        })
    
    return {
        "period_days": days,
        "data": formatted_data
    }


@router.get("/success-rate")
async def get_success_rate(db: AsyncSession = Depends(get_db)):
    """Get success rate of posts (draft -> posted)"""
    
    result = await db.execute(
        select(Post.status, func.count(Post.id))
        .group_by(Post.status)
    )
    
    status_counts = dict(result.all())
    
    total = sum(status_counts.values())
    posted = status_counts.get(PostStatus.POSTED, 0)
    approved = status_counts.get(PostStatus.APPROVED, 0)
    draft = status_counts.get(PostStatus.DRAFT, 0)
    rejected = status_counts.get(PostStatus.REJECTED, 0)
    
    success_rate = (posted / total * 100) if total > 0 else 0
    approval_rate = ((posted + approved) / total * 100) if total > 0 else 0
    
    return {
        "total_posts": total,
        "posted": posted,
        "approved": approved,
        "draft": draft,
        "rejected": rejected,
        "success_rate": round(success_rate, 2),
        "approval_rate": round(approval_rate, 2)
    }
