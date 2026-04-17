import React, { useState, useEffect } from 'react'
import { useModel } from '../contexts/ModelContext'
import { apiService } from '../services/apiService'
import toast from 'react-hot-toast'

function Demo() {
  const { isLoaded, loadModel, predictDiseases } = useModel()
  const [demoCases, setDemoCases] = useState([])
  const [selectedCase, setSelectedCase] = useState(null)
  const [predictions, setPredictions] = useState(null)
  const [isAnalyzing, setIsAnalyzing] = useState(false)

  useEffect(() => {
    const loadDemoCases = async () => {
      try {
        const data = await apiService.getDemoCases()
        setDemoCases(data.cases)
      } catch (error) {
        console.error('Erreur lors du chargement des cas de démo:', error)
      }
    }

    loadDemoCases()
  }, [])

  const handleCaseSelect = (demoCase) => {
    setSelectedCase(demoCase)
    setPredictions(null)
  }

  const handleAnalyzeCase = async () => {
    if (!selectedCase || !isLoaded) return

    setIsAnalyzing(true)
    try {
      const result = await predictDiseases(selectedCase.symptoms, true)
      setPredictions(result.predictions)
      toast.success(`Analyse terminée en ${result.prediction_time_ms}ms`)
    } catch (error) {
      toast.error('Erreur lors de l\'analyse du cas')
    } finally {
      setIsAnalyzing(false)
    }
  }

  const getConfidenceColor = (confidence) => {
    if (confidence >= 0.8) return 'success'
    if (confidence >= 0.6) return 'warning'
    if (confidence >= 0.4) return 'info'
    return 'secondary'
  }

  return (
    <div className="demo-page">
      <div className="container mt-4">
        <div className="row mb-4">
          <div className="col-12">
            <h1 className="display-6 fw-bold">
              <i className="fas fa-play-circle me-2 text-primary"></i>
              Démonstration du Système
            </h1>
            <p className="text-muted">
              Testez le système avec des cas cliniques prédéfinis
            </p>
          </div>
        </div>

        {!isLoaded && (
          <div className="alert alert-info">
            <h4>Modèle non chargé</h4>
            <p>Le modèle de diagnostic doit être chargé pour utiliser la démonstration.</p>
            <button className="btn btn-primary" onClick={loadModel}>
              <i className="fas fa-download me-2"></i>
              Charger le Modèle
            </button>
          </div>
        )}

        <div className="row">
          <div className="col-lg-4">
            <div className="card">
              <div className="card-header">
                <h5 className="mb-0">
                  <i className="fas fa-folder-open me-2"></i>
                  Cas Cliniques
                </h5>
              </div>
              <div className="card-body">
                {demoCases.map((demoCase, index) => (
                  <div
                    key={demoCase.id}
                    className={`demo-case-card ${selectedCase?.id === demoCase.id ? 'selected' : ''}`}
                    onClick={() => handleCaseSelect(demoCase)}
                  >
                    <h6>{demoCase.name}</h6>
                    <p className="text-muted mb-2">{demoCase.description}</p>
                    <small className="text-info">
                      {demoCase.symptoms.length} symptômes
                    </small>
                  </div>
                ))}
              </div>
            </div>
          </div>

          <div className="col-lg-8">
            {selectedCase ? (
              <div className="card">
                <div className="card-header">
                  <h5 className="mb-0">
                    <i className="fas fa-user-injured me-2"></i>
                    {selectedCase.name}
                  </h5>
                </div>
                <div className="card-body">
                  <div className="mb-4">
                    <h6>Description du cas :</h6>
                    <p>{selectedCase.description}</p>
                  </div>

                  <div className="mb-4">
                    <h6>Symptômes observés :</h6>
                    <div className="symptoms-display">
                      {selectedCase.symptoms.map((symptom, index) => (
                        <span key={index} className="symptom-tag">
                          {symptom}
                        </span>
                      ))}
                    </div>
                  </div>

                  <div className="mb-4">
                    <button
                      className={`btn btn-primary ${isAnalyzing ? 'btn-loading' : ''}`}
                      onClick={handleAnalyzeCase}
                      disabled={!isLoaded || isAnalyzing}
                    >
                      {isAnalyzing ? (
                        <>
                          <span className="loading-spinner me-2"></span>
                          Analyse en cours...
                        </>
                      ) : (
                        <>
                          <i className="fas fa-search me-2"></i>
                          Analyser ce Cas
                        </>
                      )}
                    </button>
                  </div>

                  {predictions && (
                    <div className="predictions-section">
                      <h6>Résultats de l'analyse :</h6>
                      <div className="predictions-list">
                        {predictions.slice(0, 5).map((prediction, index) => (
                          <div key={index} className="prediction-item">
                            <div className="row align-items-center">
                              <div className="col-md-1">
                                <div className={`rank-badge bg-${getConfidenceColor(prediction.probabilite)}`}>
                                  #{index + 1}
                                </div>
                              </div>
                              <div className="col-md-7">
                                <h6 className="mb-1">{prediction.maladie}</h6>
                              </div>
                              <div className="col-md-4">
                                <div className="confidence-bar">
                                  <div
                                    className={`confidence-fill bg-${getConfidenceColor(prediction.probabilite)}`}
                                    style={{ width: `${prediction.probabilite * 100}%` }}
                                  ></div>
                                </div>
                                <small className="text-muted">
                                  {(prediction.probabilite * 100).toFixed(1)}%
                                </small>
                              </div>
                            </div>
                          </div>
                        ))}
                      </div>
                    </div>
                  )}
                </div>
              </div>
            ) : (
              <div className="card">
                <div className="card-body text-center py-5">
                  <i className="fas fa-mouse-pointer fa-3x text-muted mb-3"></i>
                  <h5>Sélectionnez un cas clinique</h5>
                  <p className="text-muted">
                    Choisissez un cas dans la liste de gauche pour commencer la démonstration
                  </p>
                </div>
              </div>
            )}
          </div>
        </div>
      </div>

      <style jsx>{`
        .demo-case-card {
          padding: 1rem;
          margin-bottom: 1rem;
          border: 1px solid #dee2e6;
          border-radius: 8px;
          cursor: pointer;
          transition: all 0.3s ease;
        }

        .demo-case-card:hover {
          border-color: var(--primary-color);
          box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        }

        .demo-case-card.selected {
          border-color: var(--primary-color);
          background-color: #f8f9ff;
        }

        .symptoms-display {
          display: flex;
          flex-wrap: wrap;
          gap: 0.5rem;
        }

        .prediction-item {
          padding: 1rem;
          margin-bottom: 0.5rem;
          background: #f8f9fa;
          border-radius: 8px;
        }

        .rank-badge {
          width: 30px;
          height: 30px;
          border-radius: 50%;
          display: flex;
          align-items: center;
          justify-content: center;
          font-weight: bold;
          color: white;
          font-size: 0.8rem;
        }

        .confidence-bar {
          height: 6px;
          background-color: #e9ecef;
          border-radius: 3px;
          overflow: hidden;
          margin-bottom: 0.25rem;
        }

        .confidence-fill {
          height: 100%;
          transition: width 0.5s ease;
          border-radius: 3px;
        }
      `}</style>
    </div>
  )
}

export default Demo