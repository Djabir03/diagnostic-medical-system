import axios from 'axios'

// Configuration d'axios
const api = axios.create({
  baseURL: '/api',
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json',
  },
})

// Intercepteur pour les erreurs
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.data?.error) {
      throw new Error(error.response.data.error)
    } else if (error.code === 'ECONNABORTED') {
      throw new Error('Délai d\'attente dépassé')
    } else if (!error.response) {
      throw new Error('Erreur de connexion au serveur')
    } else {
      throw new Error('Une erreur est survenue')
    }
  }
)

export const apiService = {
  // Gestion du modèle
  async loadModel() {
    const response = await api.post('/load_model')
    return response.data
  },

  async getModelStatus() {
    const response = await api.get('/model_status')
    return response.data
  },

  // Prédictions
  async predictDiseases(symptoms, fastMode = true) {
    const response = await api.post('/predict', {
      symptoms,
      fast_mode: fastMode
    })
    return response.data
  },

  async predictDiseasesFast(symptoms) {
    const response = await api.post('/predict/fast', {
      symptoms
    })
    return response.data
  },

  // Analyses
  async getAnalyses(diseaseName) {
    const response = await api.get(`/analyses/${encodeURIComponent(diseaseName)}`)
    return response.data
  },

  // Confirmation de diagnostic
  async confirmDiagnosis(diseaseName, analysisResults) {
    const response = await api.post('/confirm', {
      disease_name: diseaseName,
      analysis_results: analysisResults
    })
    return response.data
  },

  // Rapport
  async generateReport() {
    const response = await api.post('/report')
    return response.data
  },

  // Données de référence
  async getDiseases() {
    const response = await api.get('/diseases')
    return response.data
  },

  async getSymptoms() {
    const response = await api.get('/symptoms')
    return response.data
  },

  async searchSymptoms(query) {
    const response = await api.get('/symptoms/search', {
      params: { q: query }
    })
    return response.data
  },

  async searchAnalyses(query) {
    const response = await api.get('/analyses/search', {
      params: { q: query }
    })
    return response.data
  },

  // Cache
  async getCacheStats() {
    const response = await api.get('/cache/stats')
    return response.data
  },

  async clearCache() {
    const response = await api.post('/cache/clear')
    return response.data
  },

  // Démonstration
  async getDemoCases() {
    const response = await api.get('/demo_cases')
    return response.data
  }
}

export default apiService