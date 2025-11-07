import React from 'react';
import { Heart, MessageCircle, Image, TrendingUp } from 'lucide-react';

const StatsCards = ({ analytics }) => {
  const stats = [
    {
      icon: <Image size={24} />,
      label: 'Total Posts',
      value: analytics.total_posts.toLocaleString(),
    },
    {
      icon: <Heart size={24} />,
      label: 'Total Likes',
      value: analytics.total_likes.toLocaleString(),
    },
    {
      icon: <MessageCircle size={24} />,
      label: 'Total Comments',
      value: analytics.total_comments.toLocaleString(),
    },
    {
      icon: <TrendingUp size={24} />,
      label: 'Avg Engagement',
      value: (analytics.average_likes + analytics.average_comments).toFixed(0),
    },
  ];

  return (
    <div className="stats-grid">
      {stats.map((stat, index) => (
        <div key={index} className="stat-card">
          <div className="stat-card-header">
            {stat.icon}
            <h3>{stat.label}</h3>
          </div>
          <div className="stat-value">{stat.value}</div>
        </div>
      ))}
    </div>
  );
};

export default StatsCards;
