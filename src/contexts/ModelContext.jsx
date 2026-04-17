import React, { createContext, useContext, useReducer, useEffect } from 'react'
import { apiService } from '../services/apiService'
import toast from 'react-hot-toast'

// État initial
const initialState = {
  isLoaded: false,
  isLoading: false,
  progress: 0,
  error: null,
  lastPredictions: null,
  lastSymptoms: [],
  cacheStats: null
}

// Actions
const MODEL_ACTIONS = {
  START_LOADING: 'START_LOADING',
  UPDATE_PROGRESS: 'UPDATE_PROGRESS',
  LOAD_SUCCESS: 'LOAD_SUCCESS',
  LOAD_ERROR: 'LOAD_ERROR',
  SET_PREDICTIONS: 'SET_PREDICTIONS',
  CLEAR_PREDICTIONS: 'CLEAR_PREDICTIONS',
  UPDATE_CACHE_STATS: 'UPDATE_CACHE_STATS'
}

// Reducer
function modelReducer(state, action) {
  switch (action.type) {
    case MODEL_ACTIONS.START_LOADING:
      return {
        ...state,
        isLoading: true,
        progress: 0,
        error: null
      }
    
    case MODEL_ACTIONS.UPDATE_PROGRESS:
      return {
        ...state,
        progress: action.payload
      }
    
    case MODEL_ACTIONS.LOAD_SUCCESS:
      return {
        ...state,
        isLoaded: true,
        isLoading: false,
        progress: 100,
        error: null
      }
    
    case MODEL_ACTIONS.LOAD_ERROR:
      return {
        ...state,
        isLoaded: false,
        isLoading: false,
        progress: 0,
        error: action.payload
      }
    
    case MODEL_ACTIONS.SET_PREDICTIONS:
      return {
        ...state,
        lastPredictions: action.payload.predictions,
        lastSymptoms: action.payload.symptoms
      }
    
    case MODEL_ACTIONS.CLEAR_PREDICTIONS:
      return {
        ...state,
        lastPredictions: null,
        lastSymptoms: []
      }
    
    case MODEL_ACTIONS.UPDATE_CACHE_STATS:
      return {
        ...state,
        cacheStats: action.payload
      }
    
    default:
      return state
  }
}

// Context
const ModelContext = createContext()

// Provider
export function ModelProvider({ children }) {
  const [state, dispatch] = useReducer(modelReducer, initialState)

  // Charger le modèle
  const loadModel = async () => {
    try {
      dispatch({ type: MODEL_ACTIONS.START_LOADING })
      
      // Démarrer le chargement
      await apiService.loadModel()
      
      // Polling pour vérifier le statut
      const checkStatus = async () => {
        try {
          const status = await apiService.getModelStatus()
          
          if (status.error) {
            dispatch({ 
              type: MODEL_ACTIONS.LOAD_ERROR, 
              payload: 'Erreur lors du chargement du modèle' 
            })
            toast.error('Erreur lors du chargement du modèle')
            return
          }
          
          dispatch({ 
            type: MODEL_ACTIONS.UPDATE_PROGRESS, 
            payload: status.progress 
          })
          
          if (status.loaded) {
            dispatch({ type: MODEL_ACTIONS.LOAD_SUCCESS })
            toast.success('Modèle chargé avec succès!')
          } else {
            // Continuer le polling
            setTimeout(checkStatus, 1000)
          }
        } catch (error) {
          dispatch({ 
            type: MODEL_ACTIONS.LOAD_ERROR, 
            payload: error.message 
          })
          toast.error('Erreur lors du chargement du modèle')
        }
      }
      
      checkStatus()
      
    } catch (error) {
      dispatch({ 
        type: MODEL_ACTIONS.LOAD_ERROR, 
        payload: error.message 
      })
      toast.error('Erreur lors du chargement du modèle')
    }
  }

  // Prédire les maladies
  const predictDiseases = async (symptoms, fastMode = true) => {
    try {
      const result = await apiService.predictDiseases(symptoms, fastMode)
      
      dispatch({
        type: MODEL_ACTIONS.SET_PREDICTIONS,
        payload: {
          predictions: result.predictions,
          symptoms: symptoms
        }
      })
      
      return result
    } catch (error) {
      toast.error('Erreur lors de la prédiction')
      throw error
    }
  }

  // Obtenir les analyses recommandées
  const getRecommendedAnalyses = async (diseaseName) => {
    try {
      return await apiService.getAnalyses(diseaseName)
    } catch (error) {
      toast.error('Erreur lors de la récupération des analyses')
      throw error
    }
  }

  // Confirmer le diagnostic
  const confirmDiagnosis = async (diseaseName, analysisResults) => {
    try {
      return await apiService.confirmDiagnosis(diseaseName, analysisResults)
    } catch (error) {
      toast.error('Erreur lors de la confirmation du diagnostic')
      throw error
    }
  }

  // Générer un rapport
  const generateReport = async () => {
    try {
      return await apiService.generateReport()
    } catch (error) {
      toast.error('Erreur lors de la génération du rapport')
      throw error
    }
  }

  // Obtenir les statistiques du cache
  const getCacheStats = async () => {
    try {
      const stats = await apiService.getCacheStats()
      dispatch({
        type: MODEL_ACTIONS.UPDATE_CACHE_STATS,
        payload: stats
      })
      return stats
    } catch (error) {
      console.error('Erreur lors de la récupération des stats du cache:', error)
    }
  }

  // Vider le cache
  const clearCache = async () => {
    try {
      await apiService.clearCache()
      await getCacheStats() // Mettre à jour les stats
      toast.success('Cache vidé avec succès')
    } catch (error) {
      toast.error('Erreur lors du vidage du cache')
    }
  }

  // Vérifier le statut du modèle au montage
  useEffect(() => {
    const checkInitialStatus = async () => {
      try {
        const status = await apiService.getModelStatus()
        if (status.loaded) {
          dispatch({ type: MODEL_ACTIONS.LOAD_SUCCESS })
        }
      } catch (error) {
        console.error('Erreur lors de la vérification du statut initial:', error)
      }
    }
    
    checkInitialStatus()
  }, [])

  const value = {
    ...state,
    loadModel,
    predictDiseases,
    getRecommendedAnalyses,
    confirmDiagnosis,
    generateReport,
    getCacheStats,
    clearCache,
    clearPredictions: () => dispatch({ type: MODEL_ACTIONS.CLEAR_PREDICTIONS })
  }

  return (
    <ModelContext.Provider value={value}>
      {children}
    </ModelContext.Provider>
  )
}

// Hook personnalisé
export function useModel() {
  const context = useContext(ModelContext)
  if (!context) {
    throw new Error('useModel must be used within a ModelProvider')
  }
  return context
}