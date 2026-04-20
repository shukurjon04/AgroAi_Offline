import axios from 'axios';

const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

// Axios instance
const api = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor - add token
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => Promise.reject(error)
);

// Response interceptor - handle errors
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('token');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

// API functions
export const authAPI = {
  login: (username, password) => {
    const formData = new FormData();
    formData.append('username', username);
    formData.append('password', password);
    return api.post('/api/auth/login', formData, {
      headers: { 'Content-Type': 'multipart/form-data' }
    });
  },
  register: (username, email, password) => {
    return api.post('/api/auth/register', {
      username: username,
      email: email,
      password: password
    });
  },
};

export const diseaseAPI = {
  detect: (file) => {
    const formData = new FormData();
    formData.append('file', file);
    return api.post('/api/disease/detect', formData, {
      headers: { 'Content-Type': 'multipart/form-data' }
    });
  },
};

export const forecastAPI = {
  predict: (data) => api.post('/api/forecast/predict', data),
};

export const decisionAPI = {
  recommend: (data) => api.post('/api/decision/recommend', data),
};

export const analyticsAPI = {
  getProfitRisk: (userId) => api.get(`/api/analytics/profit-risk/${userId}`),
  getROIAnalysis: (region) => api.get(`/api/analytics/roi-analysis/${region}`),
  getStatistics: () => api.get('/api/analytics/statistics/overview'),
  getWeather: (location) => api.get(`/api/analytics/weather/${location}`),
  getCropCalendar: (region) => api.get(`/api/analytics/crop-calendar/${region}`),
  getSmartRecommendation: (data) => api.post('/api/analytics/smart-recommendation', data),
};

export const cropsAPI = {
  getAll: (skip = 0, limit = 100) => api.get(`/api/crops?skip=${skip}&limit=${limit}`),
  search: (query, limit = 100) => api.get(`/api/crops?search=${query}&limit=${limit}`),
  filter: (filters) => {
    const params = new URLSearchParams(filters);
    return api.get(`/api/crops?${params}`);
  },
  getStats: () => api.get('/api/crops/stats'),
  getById: (id) => api.get(`/api/crops/${id}`),
  create: (data) => api.post('/api/crops', data),
};

export default api;
