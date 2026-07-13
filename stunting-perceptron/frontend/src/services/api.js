import axios from 'axios'

const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000',
  timeout: 30000,
})

api.interceptors.response.use(
  (response) => response,
  (error) => {
    const message = error.response?.data?.message
      || (error.code === 'ECONNABORTED' ? 'Server terlalu lama merespons.' : null)
      || (error.request ? 'Backend tidak dapat dijangkau.' : error.message)
    return Promise.reject(new Error(message))
  },
)

export const predictStunting = (data) => api.post('/api/predict', data).then((response) => response.data)
export const getModelInfo = () => api.get('/api/model/info').then((response) => response.data)
export const getModelMetrics = () => api.get('/api/model/metrics').then((response) => response.data)
export const getDatasetSummary = () => api.get('/api/dataset/summary').then((response) => response.data)
export const trainModel = () => api.post('/api/train', {}, { timeout: 120000 }).then((response) => response.data)
export const healthCheck = () => api.get('/api/health').then((response) => response.data)
