import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const instagramAPI = {
  // Sync data from Instagram
  syncData: async (limit = 25) => {
    const response = await api.get(`/instagram/sync?limit=${limit}`);
    return response.data;
  },

  // Get posts
  getPosts: async (limit = 25, offset = 0) => {
    const response = await api.get(`/instagram/posts?limit=${limit}&offset=${offset}`);
    return response.data;
  },

  // Get analytics
  getAnalytics: async () => {
    const response = await api.get('/instagram/analytics');
    return response.data;
  },

  // Get comments for a post
  getComments: async (postId) => {
    const response = await api.get(`/instagram/comments/${postId}`);
    return response.data;
  },

  // Get engagement timeline
  getEngagementTimeline: async () => {
    const response = await api.get('/instagram/engagement-timeline');
    return response.data;
  },
};

export default api;
