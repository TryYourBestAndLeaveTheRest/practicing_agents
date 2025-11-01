import tweepy
import httpx
import logging
from typing import Optional
from app.core.config import settings
from app.models.post import Post, Platform

logger = logging.getLogger(__name__)


class PosterService:
    """Handles posting to various social media platforms"""
    
    def __init__(self):
        self._twitter_client = None
        self._httpx_client = httpx.AsyncClient()
    
    @property
    def twitter_client(self):
        """Lazy initialization of Twitter client"""
        if self._twitter_client is None and settings.TWITTER_API_KEY:
            try:
                self._twitter_client = tweepy.Client(
                    bearer_token=settings.TWITTER_BEARER_TOKEN,
                    consumer_key=settings.TWITTER_API_KEY,
                    consumer_secret=settings.TWITTER_API_SECRET,
                    access_token=settings.TWITTER_ACCESS_TOKEN,
                    access_token_secret=settings.TWITTER_ACCESS_TOKEN_SECRET
                )
                logger.info("Twitter client initialized")
            except Exception as e:
                logger.error(f"Failed to initialize Twitter client: {str(e)}")
        return self._twitter_client
    
    async def post_to_twitter(self, post: Post) -> bool:
        """Post content to Twitter/X"""
        try:
            if not self.twitter_client:
                logger.error("Twitter client not configured")
                return False
            
            # Post tweet
            response = self.twitter_client.create_tweet(text=post.content)
            
            if response.data:
                logger.info(f"Posted to Twitter: {response.data['id']}")
                
                # Store engagement data reference
                if not post.engagement_data:
                    post.engagement_data = {}
                post.engagement_data['twitter_id'] = response.data['id']
                
                return True
            
            return False
            
        except Exception as e:
            logger.error(f"Error posting to Twitter: {str(e)}")
            return False
    
    async def post_to_facebook(self, post: Post) -> bool:
        """Post content to Facebook"""
        try:
            if not settings.FACEBOOK_ACCESS_TOKEN:
                logger.error("Facebook access token not configured")
                return False
            
            url = f"https://graph.facebook.com/v18.0/{settings.FACEBOOK_PAGE_ID}/feed"
            
            data = {
                "message": post.content,
                "access_token": settings.FACEBOOK_ACCESS_TOKEN
            }
            
            if post.image_url:
                data["link"] = post.image_url
            
            response = await self._httpx_client.post(url, data=data)
            
            if response.status_code == 200:
                result = response.json()
                logger.info(f"Posted to Facebook: {result.get('id')}")
                
                if not post.engagement_data:
                    post.engagement_data = {}
                post.engagement_data['facebook_id'] = result.get('id')
                
                return True
            else:
                logger.error(f"Facebook API error: {response.text}")
                return False
            
        except Exception as e:
            logger.error(f"Error posting to Facebook: {str(e)}")
            return False
    
    async def post_to_instagram(self, post: Post) -> bool:
        """Post content to Instagram"""
        try:
            if not settings.INSTAGRAM_ACCESS_TOKEN:
                logger.error("Instagram access token not configured")
                return False
            
            # Instagram requires an image
            if not post.image_url:
                logger.error("Instagram posts require an image_url")
                return False
            
            # Create media container
            url = f"https://graph.facebook.com/v18.0/{settings.INSTAGRAM_BUSINESS_ACCOUNT_ID}/media"
            
            data = {
                "image_url": post.image_url,
                "caption": post.content,
                "access_token": settings.INSTAGRAM_ACCESS_TOKEN
            }
            
            response = await self._httpx_client.post(url, data=data)
            
            if response.status_code == 200:
                creation_id = response.json().get('id')
                
                # Publish the media
                publish_url = f"https://graph.facebook.com/v18.0/{settings.INSTAGRAM_BUSINESS_ACCOUNT_ID}/media_publish"
                publish_data = {
                    "creation_id": creation_id,
                    "access_token": settings.INSTAGRAM_ACCESS_TOKEN
                }
                
                publish_response = await self._httpx_client.post(publish_url, data=publish_data)
                
                if publish_response.status_code == 200:
                    result = publish_response.json()
                    logger.info(f"Posted to Instagram: {result.get('id')}")
                    
                    if not post.engagement_data:
                        post.engagement_data = {}
                    post.engagement_data['instagram_id'] = result.get('id')
                    
                    return True
            
            logger.error(f"Instagram API error: {response.text}")
            return False
            
        except Exception as e:
            logger.error(f"Error posting to Instagram: {str(e)}")
            return False
    
    async def post_to_linkedin(self, post: Post) -> bool:
        """Post content to LinkedIn"""
        try:
            if not settings.LINKEDIN_ACCESS_TOKEN:
                logger.error("LinkedIn access token not configured")
                return False
            
            url = "https://api.linkedin.com/v2/ugcPosts"
            
            headers = {
                "Authorization": f"Bearer {settings.LINKEDIN_ACCESS_TOKEN}",
                "Content-Type": "application/json",
                "X-Restli-Protocol-Version": "2.0.0"
            }
            
            data = {
                "author": f"urn:li:organization:{settings.LINKEDIN_ORGANIZATION_ID}",
                "lifecycleState": "PUBLISHED",
                "specificContent": {
                    "com.linkedin.ugc.ShareContent": {
                        "shareCommentary": {
                            "text": post.content
                        },
                        "shareMediaCategory": "NONE"
                    }
                },
                "visibility": {
                    "com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"
                }
            }
            
            response = await self._httpx_client.post(url, headers=headers, json=data)
            
            if response.status_code in [200, 201]:
                result = response.json()
                logger.info(f"Posted to LinkedIn: {result.get('id')}")
                
                if not post.engagement_data:
                    post.engagement_data = {}
                post.engagement_data['linkedin_id'] = result.get('id')
                
                return True
            else:
                logger.error(f"LinkedIn API error: {response.text}")
                return False
            
        except Exception as e:
            logger.error(f"Error posting to LinkedIn: {str(e)}")
            return False
    
    async def post_content(self, post: Post) -> bool:
        """Route post to appropriate platform"""
        
        platform_handlers = {
            Platform.TWITTER: self.post_to_twitter,
            Platform.FACEBOOK: self.post_to_facebook,
            Platform.INSTAGRAM: self.post_to_instagram,
            Platform.LINKEDIN: self.post_to_linkedin,
        }
        
        handler = platform_handlers.get(post.platform)
        
        if not handler:
            logger.error(f"No handler for platform: {post.platform}")
            return False
        
        return await handler(post)
    
    async def close(self):
        """Cleanup resources"""
        await self._httpx_client.aclose()


# Singleton instance
poster_service = PosterService()
