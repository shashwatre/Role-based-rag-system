import axios from 'axios';

const API_BASE_URL = 'http://127.0.0.1:8000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const fetchRoles = async () => {
  const response = await api.get('/roles');
  return response.data;
};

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

export const sendChatMessage = async (query, role) => {
  const response = await api.post('/chat', { query, role });
  return response.data;
};

export default api;
