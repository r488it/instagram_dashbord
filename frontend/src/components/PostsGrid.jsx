import React from 'react';
import { Heart, MessageCircle, Play } from 'lucide-react';

const PostsGrid = ({ posts }) => {
  return (
    <div className="posts-grid">
      {posts.map((post) => (
        <div key={post.id} className="post-card">
          <a href={post.permalink} target="_blank" rel="noopener noreferrer">
            <img
              src={post.media_url}
              alt={post.caption || 'Instagram post'}
              className="post-image"
            />
          </a>
          <div className="post-content">
            <span className={`media-type-badge media-type-${post.media_type}`}>
              {post.media_type}
            </span>
            {post.caption && (
              <p className="post-caption">{post.caption}</p>
            )}
            <div className="post-stats">
              <div className="post-stat">
                <Heart size={18} />
                <strong>{post.like_count.toLocaleString()}</strong>
              </div>
              <div className="post-stat">
                <MessageCircle size={18} />
                <strong>{post.comments_count.toLocaleString()}</strong>
              </div>
              {post.media_type === 'VIDEO' && post.video_views && (
                <div className="post-stat">
                  <Play size={18} />
                  <strong>{post.video_views.toLocaleString()}</strong>
                </div>
              )}
            </div>
          </div>
        </div>
      ))}
    </div>
  );
};

export default PostsGrid;
