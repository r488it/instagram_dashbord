import React, { useState, useEffect } from 'react';
import { instagramAPI } from '../services/api';
import StatsCards from './StatsCards';
import EngagementChart from './EngagementChart';
import MediaTypeChart from './MediaTypeChart';
import PostsGrid from './PostsGrid';
import { RefreshCw } from 'lucide-react';

const Dashboard = () => {
  const [analytics, setAnalytics] = useState(null);
  const [posts, setPosts] = useState([]);
  const [timeline, setTimeline] = useState([]);
  const [loading, setLoading] = useState(true);
  const [syncing, setSyncing] = useState(false);
  const [error, setError] = useState(null);

  const fetchData = async () => {
    try {
      setLoading(true);
      setError(null);

      const [analyticsData, postsData, timelineData] = await Promise.all([
        instagramAPI.getAnalytics(),
        instagramAPI.getPosts(50),
        instagramAPI.getEngagementTimeline(),
      ]);

      setAnalytics(analyticsData);
      setPosts(postsData.posts);
      setTimeline(timelineData.timeline);
    } catch (err) {
      console.error('Error fetching data:', err);
      setError(err.response?.data?.detail || 'Failed to fetch data. Make sure the backend is running and configured correctly.');
    } finally {
      setLoading(false);
    }
  };

  const handleSync = async () => {
    try {
      setSyncing(true);
      setError(null);

      await instagramAPI.syncData(50);

      // Refresh data after sync
      await fetchData();

      alert('Instagram data synced successfully!');
    } catch (err) {
      console.error('Error syncing data:', err);
      setError(err.response?.data?.detail || 'Failed to sync Instagram data. Please check your API credentials.');
    } finally {
      setSyncing(false);
    }
  };

  useEffect(() => {
    fetchData();
  }, []);

  if (loading) {
    return <div className="loading">Loading dashboard...</div>;
  }

  return (
    <div className="dashboard-container">
      <button
        className="sync-button"
        onClick={handleSync}
        disabled={syncing}
      >
        <RefreshCw size={20} className={syncing ? 'spinner' : ''} />
        {syncing ? 'Syncing...' : 'Sync Instagram Data'}
      </button>

      {error && (
        <div className="error">
          {error}
        </div>
      )}

      {analytics && (
        <>
          <StatsCards analytics={analytics} />

          <div className="charts-container">
            <EngagementChart timeline={timeline} />
            <MediaTypeChart distribution={analytics.media_type_distribution} />
          </div>

          <div className="top-posts-section">
            <h2>Your Instagram Posts</h2>
            <PostsGrid posts={posts} />
          </div>
        </>
      )}
    </div>
  );
};

export default Dashboard;
