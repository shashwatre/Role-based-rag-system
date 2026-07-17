import axios from 'axios';

const API_BASE_URL = 'http://127.0.0.1:8000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// ── Axios request interceptor for JWT ──────────────────────────────
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// ── Roles ─────────────────────────────────────────────────────────
export const fetchRoles = async () => {
  const response = await api.get('/roles');
  return response.data;
};

// ── Authentication ────────────────────────────────────────────────
export const registerUser = async (name, email, password, role) => {
  const response = await api.post('/auth/register', { name, email, password, role });
  return response.data;
};

export const loginUser = async (email, password) => {
  const response = await api.post('/auth/login', { email, password });
  return response.data;
};

export const fetchCurrentUser = async () => {
  const response = await api.get('/auth/me');
  return response.data;
};

// ── Documents ─────────────────────────────────────────────────────
export const uploadDocument = async (file, allowedRoles) => {
  const formData = new FormData();
  formData.append('file', file);
  if (allowedRoles) {
    formData.append('allowed_roles', allowedRoles);
  }
  
  const response = await api.post('/upload', formData, {
    headers: {
      'Content-Type': 'multipart/form-data',
    },
  });
  return response.data;
};

// ── Chat ──────────────────────────────────────────────────────────
export const sendChatMessage = async (query) => {
  // role is no longer needed/trusted on frontend - backend retrieves user role from JWT
  const response = await api.post('/chat', { query });
  return response.data;
};

export default api;
