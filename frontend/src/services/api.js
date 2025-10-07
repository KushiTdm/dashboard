import axios from 'axios';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API_URL = `${BACKEND_URL}/api`;

// Instance axios avec configuration
const api = axios.create({
  baseURL: API_URL,
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json'
  }
});

// Intercepteur pour les erreurs
api.interceptors.response.use(
  response => response,
  error => {
    console.error('API Error:', error);
    return Promise.reject(error);
  }
);

// Services API
export const destinationAPI = {
  getAll: async () => {
    const response = await api.get('/destinations');
    return response.data;
  },
  
  getTop: async (limit = 5) => {
    const response = await api.get(`/destinations/top?limit=${limit}`);
    return response.data;
  },
  
  getById: async (id) => {
    const response = await api.get(`/destinations/${id}`);
    return response.data;
  },
  
  search: async (query) => {
    const response = await api.get(`/destinations/search?q=${query}`);
    return response.data;
  }
};

export const flightAPI = {
  getAll: async (origin = null) => {
    const url = origin ? `/flights?origin=${origin}` : '/flights';
    const response = await api.get(url);
    return response.data;
  },
  
  getCheapest: async (origin, limit = 5) => {
    const response = await api.get(`/flights/cheapest?origin=${origin}&limit=${limit}`);
    return response.data;
  },
  
  getDirect: async (origin) => {
    const response = await api.get(`/flights/direct?origin=${origin}`);
    return response.data;
  },
  
  getByDestination: async (destinationId) => {
    const response = await api.get(`/flights/destination/${destinationId}`);
    return response.data;
  }
};

export const costAPI = {
  getByDestination: async (destinationId) => {
    const response = await api.get(`/costs/destination/${destinationId}`);
    return response.data;
  },
  
  getBreakdown: async (destinationId) => {
    const response = await api.get(`/costs/destination/${destinationId}/breakdown`);
    return response.data;
  },
  
  getByCategory: async (destinationId, category) => {
    const response = await api.get(`/costs/destination/${destinationId}/category/${category}`);
    return response.data;
  },
  
  compare: async (destinationIds, category) => {
    const params = new URLSearchParams();
    destinationIds.forEach(id => params.append('destination_ids', id));
    params.append('category', category);
    const response = await api.get(`/costs/compare?${params}`);
    return response.data;
  }
};

export const healthAPI = {
  check: async () => {
    const response = await api.get('/health');
    return response.data;
  }
};

export default api;
