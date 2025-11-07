from fastapi import APIRouter, HTTPException, Depends
from typing import List, Dict, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, desc
from datetime import datetime

from app.services.instagram_api import instagram_service
from app.services.database import get_session
from app.models import InstagramPost, InstagramComment

router = APIRouter(prefix="/api/instagram", tags=["instagram"])


@router.get("/sync")
async def sync_instagram_data(
    limit: int = 25,
    db: AsyncSession = Depends(get_session)
):
    """
    Sync Instagram data from API to database

    Args:
        limit: Number of posts to fetch (max 100)
    """
    try:
        # Fetch media from Instagram API
        media_list = await instagram_service.get_user_media(limit=limit)

        synced_posts = []
        synced_comments = 0

        for media in media_list:
            # Check if post already exists
            result = await db.execute(
                select(InstagramPost).where(InstagramPost.id == media["id"])
            )
            existing_post = result.scalar_one_or_none()

            # Parse timestamp
            timestamp = datetime.fromisoformat(media["timestamp"].replace("Z", "+00:00"))

            # Prepare post data
            post_data = {
                "id": media["id"],
                "media_type": media.get("media_type"),
                "media_url": media.get("media_url"),
                "permalink": media.get("permalink"),
                "caption": media.get("caption"),
                "timestamp": timestamp,
                "like_count": media.get("like_count", 0),
                "comments_count": media.get("comments_count", 0),
                "last_updated": datetime.utcnow()
            }

            # For video posts, try to get view count from insights
            if media.get("media_type") == "VIDEO":
                try:
                    insights = await instagram_service.get_media_insights(media["id"])
                    # Note: Video views might not be available via insights for all accounts
                    # You might need to use media.get("video_views") if available
                except Exception as e:
                    print(f"Could not fetch video insights: {e}")

            if existing_post:
                # Update existing post
                for key, value in post_data.items():
                    setattr(existing_post, key, value)
            else:
                # Create new post
                new_post = InstagramPost(**post_data)
                db.add(new_post)

            synced_posts.append(media["id"])

            # Sync comments for this post
            comments = await instagram_service.get_media_comments(media["id"])
            for comment in comments:
                result = await db.execute(
                    select(InstagramComment).where(InstagramComment.id == comment["id"])
                )
                existing_comment = result.scalar_one_or_none()

                comment_timestamp = datetime.fromisoformat(
                    comment["timestamp"].replace("Z", "+00:00")
                )

                comment_data = {
                    "id": comment["id"],
                    "post_id": media["id"],
                    "text": comment.get("text", ""),
                    "username": comment.get("username", ""),
                    "timestamp": comment_timestamp,
                    "like_count": comment.get("like_count", 0),
                    "last_updated": datetime.utcnow()
                }

                if existing_comment:
                    for key, value in comment_data.items():
                        setattr(existing_comment, key, value)
                else:
                    new_comment = InstagramComment(**comment_data)
                    db.add(new_comment)
                    synced_comments += 1

        await db.commit()

        return {
            "status": "success",
            "synced_posts": len(synced_posts),
            "synced_comments": synced_comments,
            "post_ids": synced_posts
        }

    except Exception as e:
        await db.rollback()
        raise HTTPException(status_code=500, detail=f"Error syncing data: {str(e)}")


@router.get("/posts")
async def get_posts(
    limit: int = 25,
    offset: int = 0,
    db: AsyncSession = Depends(get_session)
):
    """Get posts from database"""
    try:
        result = await db.execute(
            select(InstagramPost)
            .where(InstagramPost.is_active == True)
            .order_by(desc(InstagramPost.timestamp))
            .limit(limit)
            .offset(offset)
        )
        posts = result.scalars().all()

        return {
            "posts": [
                {
                    "id": post.id,
                    "media_type": post.media_type,
                    "media_url": post.media_url,
                    "permalink": post.permalink,
                    "caption": post.caption,
                    "timestamp": post.timestamp.isoformat() if post.timestamp else None,
                    "like_count": post.like_count,
                    "comments_count": post.comments_count,
                    "video_views": post.video_views,
                    "engagement_rate": post.engagement_rate,
                }
                for post in posts
            ],
            "total": len(posts)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching posts: {str(e)}")


@router.get("/analytics")
async def get_analytics(db: AsyncSession = Depends(get_session)):
    """Get analytics summary"""
    try:
        # Get all posts
        result = await db.execute(
            select(InstagramPost).where(InstagramPost.is_active == True)
        )
        posts = result.scalars().all()

        if not posts:
            return {
                "total_posts": 0,
                "total_likes": 0,
                "total_comments": 0,
                "total_video_views": 0,
                "average_likes": 0,
                "average_comments": 0,
                "engagement_rate": 0,
                "top_posts": []
            }

        total_likes = sum(post.like_count for post in posts)
        total_comments = sum(post.comments_count for post in posts)
        total_video_views = sum(post.video_views or 0 for post in posts)

        # Calculate averages
        avg_likes = total_likes / len(posts) if posts else 0
        avg_comments = total_comments / len(posts) if posts else 0

        # Get top performing posts
        top_posts = sorted(
            posts,
            key=lambda p: (p.like_count + p.comments_count),
            reverse=True
        )[:5]

        # Media type distribution
        media_types = {}
        for post in posts:
            media_types[post.media_type] = media_types.get(post.media_type, 0) + 1

        return {
            "total_posts": len(posts),
            "total_likes": total_likes,
            "total_comments": total_comments,
            "total_video_views": total_video_views,
            "average_likes": round(avg_likes, 2),
            "average_comments": round(avg_comments, 2),
            "media_type_distribution": media_types,
            "top_posts": [
                {
                    "id": post.id,
                    "media_url": post.media_url,
                    "permalink": post.permalink,
                    "like_count": post.like_count,
                    "comments_count": post.comments_count,
                    "total_engagement": post.like_count + post.comments_count,
                    "caption": post.caption[:100] + "..." if post.caption and len(post.caption) > 100 else post.caption
                }
                for post in top_posts
            ]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching analytics: {str(e)}")


@router.get("/comments/{post_id}")
async def get_post_comments(
    post_id: str,
    db: AsyncSession = Depends(get_session)
):
    """Get comments for a specific post"""
    try:
        result = await db.execute(
            select(InstagramComment)
            .where(InstagramComment.post_id == post_id)
            .order_by(desc(InstagramComment.timestamp))
        )
        comments = result.scalars().all()

        return {
            "post_id": post_id,
            "total_comments": len(comments),
            "comments": [
                {
                    "id": comment.id,
                    "text": comment.text,
                    "username": comment.username,
                    "timestamp": comment.timestamp.isoformat() if comment.timestamp else None,
                    "like_count": comment.like_count
                }
                for comment in comments
            ]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching comments: {str(e)}")


@router.get("/engagement-timeline")
async def get_engagement_timeline(db: AsyncSession = Depends(get_session)):
    """Get engagement metrics over time"""
    try:
        result = await db.execute(
            select(InstagramPost)
            .where(InstagramPost.is_active == True)
            .order_by(InstagramPost.timestamp)
        )
        posts = result.scalars().all()

        timeline = []
        for post in posts:
            timeline.append({
                "date": post.timestamp.isoformat() if post.timestamp else None,
                "likes": post.like_count,
                "comments": post.comments_count,
                "engagement": post.like_count + post.comments_count,
                "media_type": post.media_type
            })

        return {
            "timeline": timeline
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching timeline: {str(e)}")
