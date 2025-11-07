from sqlalchemy import Column, Integer, String, DateTime, Boolean
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()


class InstagramPost(Base):
    """Instagram post data model"""

    __tablename__ = "instagram_posts"

    id = Column(String, primary_key=True)
    media_type = Column(String)  # IMAGE, VIDEO, CAROUSEL_ALBUM
    media_url = Column(String)
    permalink = Column(String)
    caption = Column(String, nullable=True)
    timestamp = Column(DateTime)

    # Metrics
    like_count = Column(Integer, default=0)
    comments_count = Column(Integer, default=0)
    video_views = Column(Integer, default=0, nullable=True)

    # Engagement metrics
    engagement_rate = Column(String, nullable=True)

    # Tracking
    last_updated = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    is_active = Column(Boolean, default=True)

    def __repr__(self):
        return f"<InstagramPost(id={self.id}, type={self.media_type}, likes={self.like_count})>"


class InstagramComment(Base):
    """Instagram comment data model"""

    __tablename__ = "instagram_comments"

    id = Column(String, primary_key=True)
    post_id = Column(String)
    text = Column(String)
    username = Column(String)
    timestamp = Column(DateTime)
    like_count = Column(Integer, default=0)

    last_updated = Column(DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<InstagramComment(id={self.id}, post_id={self.post_id})>"
