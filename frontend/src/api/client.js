import axios from 'axios';

const BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add token to requests
api.interceptors.request.use(config => {
  const token = localStorage.getItem('pol_token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Handle response errors
api.interceptors.response.use(
  response => response,
  error => {
    if (error.response?.status === 401) {
      localStorage.removeItem('pol_token');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

export const authAPI = {
  register: (data) => api.post('/auth/register', data),
  login: (data) => api.post('/auth/login', data),
  me: () => api.get('/auth/me'),
};

export const challengeAPI = {
  list: (params = {}) => api.get('/challenges', { params }),
  get: (id) => api.get(`/challenges/${id}`),
};

export const submissionAPI = {
  submit: (data) => api.post('/submissions/submit', data),
  mySubmissions: (params = {}) => api.get('/submissions/me', { params }),
  get: (id) => api.get(`/submissions/${id}`),
};

export const proofAPI = {
  get: (tokenId) => api.get(`/proof/${tokenId}`),
  verify: (tokenId, proofHash) => api.get(`/proof/verify/${tokenId}/${proofHash}`),
};

export default api;
