import httpx
from typing import List, Dict, Optional
from datetime import datetime
from app.core.config import settings


class InstagramAPIService:
    """Service for interacting with Instagram Graph API"""

    BASE_URL = "https://graph.facebook.com/v18.0"

    def __init__(self):
        self.access_token = settings.instagram_access_token
        self.user_id = settings.instagram_user_id

    async def get_user_media(self, limit: int = 25) -> List[Dict]:
        """
        Fetch user's media posts

        Args:
            limit: Number of posts to fetch (default: 25, max: 100)

        Returns:
            List of media objects
        """
        url = f"{self.BASE_URL}/{self.user_id}/media"
        params = {
            "fields": "id,media_type,media_url,permalink,caption,timestamp,like_count,comments_count",
            "access_token": self.access_token,
            "limit": min(limit, 100)
        }

        async with httpx.AsyncClient() as client:
            response = await client.get(url, params=params)
            response.raise_for_status()
            data = response.json()
            return data.get("data", [])

    async def get_media_insights(self, media_id: str) -> Dict:
        """
        Get insights for a specific media post

        Args:
            media_id: Instagram media ID

        Returns:
            Dictionary with insights data
        """
        url = f"{self.BASE_URL}/{media_id}/insights"

        # Different metrics for different media types
        metrics = "engagement,impressions,reach,saved"

        params = {
            "metric": metrics,
            "access_token": self.access_token
        }

        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(url, params=params)
                response.raise_for_status()
                data = response.json()

                # Transform insights into a more usable format
                insights = {}
                for insight in data.get("data", []):
                    insights[insight["name"]] = insight["values"][0]["value"]

                return insights
        except httpx.HTTPStatusError as e:
            # Some media types don't support all insights
            print(f"Error fetching insights for {media_id}: {e}")
            return {}

    async def get_media_details(self, media_id: str) -> Dict:
        """
        Get detailed information about a specific media

        Args:
            media_id: Instagram media ID

        Returns:
            Media details dictionary
        """
        url = f"{self.BASE_URL}/{media_id}"
        params = {
            "fields": "id,media_type,media_url,permalink,caption,timestamp,like_count,comments_count,thumbnail_url",
            "access_token": self.access_token
        }

        async with httpx.AsyncClient() as client:
            response = await client.get(url, params=params)
            response.raise_for_status()
            return response.json()

    async def get_media_comments(self, media_id: str, limit: int = 50) -> List[Dict]:
        """
        Get comments for a specific media

        Args:
            media_id: Instagram media ID
            limit: Number of comments to fetch

        Returns:
            List of comment objects
        """
        url = f"{self.BASE_URL}/{media_id}/comments"
        params = {
            "fields": "id,text,username,timestamp,like_count",
            "access_token": self.access_token,
            "limit": min(limit, 100)
        }

        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(url, params=params)
                response.raise_for_status()
                data = response.json()
                return data.get("data", [])
        except httpx.HTTPStatusError:
            # Comments might be disabled
            return []

    async def get_account_insights(self, metric: str, period: str = "day") -> Dict:
        """
        Get account-level insights

        Args:
            metric: Metric name (e.g., 'impressions', 'reach', 'profile_views')
            period: Time period ('day', 'week', 'days_28')

        Returns:
            Insights data
        """
        url = f"{self.BASE_URL}/{self.user_id}/insights"
        params = {
            "metric": metric,
            "period": period,
            "access_token": self.access_token
        }

        async with httpx.AsyncClient() as client:
            response = await client.get(url, params=params)
            response.raise_for_status()
            return response.json()

    def calculate_engagement_rate(self, likes: int, comments: int, followers: int) -> float:
        """
        Calculate engagement rate

        Args:
            likes: Number of likes
            comments: Number of comments
            followers: Number of followers

        Returns:
            Engagement rate as percentage
        """
        if followers == 0:
            return 0.0

        engagement = likes + comments
        return round((engagement / followers) * 100, 2)


# Singleton instance
instagram_service = InstagramAPIService()
