from openai import AsyncOpenAI
from app.core.config import settings
from app.models.post import Platform
from typing import List, Optional
import logging

logger = logging.getLogger(__name__)

client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY)


class ContentGenerator:
    """Generates social media content using OpenAI API"""
    
    PLATFORM_PROMPTS = {
        Platform.TWITTER: """
        Create an engaging tweet for CampusCart, a student marketplace platform.
        
        Guidelines:
        - Keep it under 280 characters
        - Make it conversational and relatable to college students
        - Include relevant emojis (1-2)
        - Consider adding a call-to-action
        - Avoid hashtags unless highly relevant
        
        Topic: {topic}
        
        Generate only the tweet text, nothing else.
        """,
        
        Platform.LINKEDIN: """
        Create a professional LinkedIn post for CampusCart, a student marketplace platform.
        
        Guidelines:
        - Professional yet approachable tone
        - 150-300 words ideal
        - Focus on value proposition, student success stories, or market insights
        - Include 2-3 relevant hashtags at the end
        - Consider starting with a hook or question
        
        Topic: {topic}
        
        Generate only the post text, nothing else.
        """,
        
        Platform.INSTAGRAM: """
        Create an Instagram caption for CampusCart, a student marketplace platform.
        
        Guidelines:
        - Engaging and visual-first mindset
        - 125-150 words
        - Use line breaks for readability
        - Include 5-8 relevant hashtags
        - Conversational tone with emojis
        - Include a call-to-action
        
        Topic: {topic}
        
        Generate only the caption text, nothing else.
        """,
        
        Platform.FACEBOOK: """
        Create a Facebook post for CampusCart, a student marketplace platform.
        
        Guidelines:
        - Friendly and community-focused tone
        - 100-250 words
        - Encourage engagement (questions, polls ideas)
        - Can be slightly longer and more detailed than Twitter
        - Use 1-2 emojis sparingly
        
        Topic: {topic}
        
        Generate only the post text, nothing else.
        """
    }
    
    DEFAULT_TOPICS = [
        "Student housing tips for new semester",
        "How to save money on textbooks",
        "Selling unused dorm items before break",
        "Finding roommates through campus communities",
        "Sustainable student living tips",
        "Campus life productivity hacks",
        "Budget-friendly meal prep for students",
        "End of semester decluttering guide"
    ]
    
    async def generate_post(
        self,
        platform: Platform,
        topic: Optional[str] = None,
        model: str = "gpt-4o-mini"
    ) -> str:
        """Generate a single post for a specific platform"""
        
        if not topic:
            # Use a default topic if none provided
            import random
            topic = random.choice(self.DEFAULT_TOPICS)
        
        prompt_template = self.PLATFORM_PROMPTS.get(platform)
        if not prompt_template:
            raise ValueError(f"No prompt template for platform: {platform}")
        
        prompt = prompt_template.format(topic=topic)
        
        try:
            logger.info(f"Generating content for {platform} on topic: {topic}")
            
            response = await client.chat.completions.create(
                model=model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are a social media content creator specializing in student-focused brands. Create authentic, engaging content that resonates with college students."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.8,
                max_tokens=500
            )
            
            content = response.choices[0].message.content.strip()
            logger.info(f"Successfully generated content for {platform}")
            
            return content
            
        except Exception as e:
            logger.error(f"Error generating content: {str(e)}")
            raise
    
    async def generate_multiple_posts(
        self,
        platforms: List[Platform],
        topic: Optional[str] = None,
        variations_per_platform: int = 3,
        model: str = "gpt-4o-mini"
    ) -> List[dict]:
        """Generate multiple post variations for multiple platforms"""
        
        results = []
        
        for platform in platforms:
            for i in range(variations_per_platform):
                try:
                    content = await self.generate_post(platform, topic, model)
                    results.append({
                        "platform": platform,
                        "content": content,
                        "topic": topic,
                        "model": model,
                        "variation": i + 1
                    })
                except Exception as e:
                    logger.error(f"Failed to generate variation {i+1} for {platform}: {str(e)}")
        
        return results


# Singleton instance
content_generator = ContentGenerator()
