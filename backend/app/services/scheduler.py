from apscheduler.schedulers.asyncio import AsyncIOScheduler
from datetime import datetime
import logging
from sqlalchemy import select
from app.models.post import Post, PostStatus
from app.core.database import AsyncSessionLocal
from app.services.poster import poster_service

logger = logging.getLogger(__name__)


class SchedulerService:
    """Manages scheduling and automatic posting of approved content"""
    
    def __init__(self):
        self.scheduler = AsyncIOScheduler()
        self.scheduler.add_job(
            self.check_and_post_scheduled,
            'interval',
            minutes=5,
            id='check_scheduled_posts'
        )
    
    def start(self):
        """Start the scheduler"""
        if not self.scheduler.running:
            self.scheduler.start()
            logger.info("Scheduler started")
    
    def shutdown(self):
        """Shutdown the scheduler"""
        if self.scheduler.running:
            self.scheduler.shutdown()
            logger.info("Scheduler shutdown")
    
    async def check_and_post_scheduled(self):
        """Check for scheduled posts that need to be posted"""
        logger.info("Checking for scheduled posts...")
        
        async with AsyncSessionLocal() as session:
            try:
                # Find approved posts scheduled for now or earlier
                now = datetime.utcnow()
                
                result = await session.execute(
                    select(Post)
                    .where(Post.status == PostStatus.APPROVED)
                    .where(Post.scheduled_time <= now)
                )
                
                posts_to_publish = result.scalars().all()
                
                logger.info(f"Found {len(posts_to_publish)} posts to publish")
                
                for post in posts_to_publish:
                    try:
                        # Attempt to post
                        success = await poster_service.post_content(post)
                        
                        if success:
                            post.status = PostStatus.POSTED
                            post.posted_time = datetime.utcnow()
                            logger.info(f"Successfully posted {post.id} to {post.platform}")
                        else:
                            post.error_message = "Failed to post (check logs)"
                            logger.error(f"Failed to post {post.id}")
                        
                        await session.commit()
                        
                    except Exception as e:
                        logger.error(f"Error posting {post.id}: {str(e)}")
                        post.error_message = str(e)
                        await session.commit()
                
            except Exception as e:
                logger.error(f"Error in check_and_post_scheduled: {str(e)}")


# Singleton instance
scheduler_service = SchedulerService()
