import React, { useState, useEffect } from 'react'
import { useModel } from '../../contexts/ModelContext'
import toast from 'react-hot-toast'

function AnalysisRecommendations({ disease, onComplete, onBack }) {
  const { getRecommendedAnalyses } = useModel()
  const [analyses, setAnalyses] = useState(null)
  const [isLoading, setIsLoading] = useState(true)
  const [selectedAnalyses, setSelectedAnalyses] = useState([])

  useEffect(() => {
    const loadAnalyses = async () => {
      setIsLoading(true)
      try {
        const analysisData = await getRecommendedAnalyses(disease.maladie)
        setAnalyses(analysisData)
        
        // Pré-sélectionner toutes les analyses recommandées
        if (analysisData.analyses_biologiques) {
          const analysisItems = analysisData.analyses_biologiques.split(',').map(item => item.trim())
          setSelectedAnalyses(analysisItems)
        }
      } catch (error) {
        toast.error('Erreur lors du chargement des analyses recommandées')
      } finally {
        setIsLoading(false)
      }
    }

    loadAnalyses()
  }, [disease, getRecommendedAnalyses])

  const handleAnalysisToggle = (analysis) => {
    setSelectedAnalyses(prev => {
      if (prev.includes(analysis)) {
        return prev.filter(item => item !== analysis)
      } else {
        return [...prev, analysis]
      }
    })
  }

  const handleContinue = () => {
    if (selectedAnalyses.length === 0) {
      toast.error('Veuillez sélectionner au moins une analyse')
      return
    }
    onComplete(selectedAnalyses)
  }

  if (isLoading) {
    return (
      <div className="card">
        <div className="card-body text-center py-5">
          <div className="loading-spinner mb-3"></div>
          <h5>Chargement des analyses recommandées...</h5>
        </div>
      </div>
    )
  }

  if (!analyses) {
    return (
      <div className="card">
        <div className="card-body text-center py-5">
          <i className="fas fa-exclamation-triangle fa-3x text-warning mb-3"></i>
          <h5>Aucune analyse trouvée</h5>
          <p className="text-muted">
            Aucune analyse recommandée n'a été trouvée pour cette maladie.
          </p>
          <button className="btn btn-outline-secondary" onClick={onBack}>
            <i className="fas fa-arrow-left me-2"></i>
            Retour
          </button>
        </div>
      </div>
    )
  }

  const analysisItems = analyses.analyses_biologiques ? 
    analyses.analyses_biologiques.split(',').map(item => item.trim()) : []

  const expectedResults = analyses.resultats_attendus ? 
    analyses.resultats_attendus.split(',').map(item => item.trim()) : []

  return (
    <div className="analysis-recommendations">
      <div className="row">
        <div className="col-lg-8">
          <div className="card">
            <div className="card-header">
              <h4 className="mb-0">
                <i className="fas fa-flask me-2 text-primary"></i>
                Analyses Recommandées
              </h4>
            </div>
            <div className="card-body">
              <div className="mb-4">
                <h6>Maladie sélectionnée :</h6>
                <div className="alert alert-info">
                  <strong>{disease.maladie}</strong>
                  <br />
                  <small>Confiance : {(disease.probabilite * 100).toFixed(1)}%</small>
                </div>
              </div>

              <div className="mb-4">
                <h6>Analyses biologiques et examens recommandés :</h6>
                <div className="analyses-list">
                  {analysisItems.map((analysis, index) => (
                    <div key={index} className="analysis-item">
                      <div className="form-check">
                        <input
                          className="form-check-input"
                          type="checkbox"
                          id={`analysis-${index}`}
                          checked={selectedAnalyses.includes(analysis)}
                          onChange={() => handleAnalysisToggle(analysis)}
                        />
                        <label className="form-check-label" htmlFor={`analysis-${index}`}>
                          <strong>{analysis}</strong>
                          {expectedResults[index] && (
                            <div className="expected-result">
                              <small className="text-muted">
                                Résultat attendu : {expectedResults[index]}
                              </small>
                            </div>
                          )}
                        </label>
                      </div>
                    </div>
                  ))}
                </div>
              </div>

              {selectedAnalyses.length > 0 && (
                <div className="mb-4">
                  <h6>Analyses sélectionnées ({selectedAnalyses.length}) :</h6>
                  <div className="selected-analyses">
                    {selectedAnalyses.map((analysis, index) => (
                      <span key={index} className="analysis-tag">
                        {analysis}
                        <button
                          type="button"
                          className="btn-close ms-2"
                          aria-label="Supprimer"
                          onClick={() => handleAnalysisToggle(analysis)}
                          style={{ fontSize: '0.7rem' }}
                        ></button>
                      </span>
                    ))}
                  </div>
                </div>
              )}
            </div>
          </div>
        </div>

        <div className="col-lg-4">
          <div className="card">
            <div className="card-header">
              <h5 className="mb-0">
                <i className="fas fa-info-circle me-2 text-info"></i>
                Instructions
              </h5>
            </div>
            <div className="card-body">
              <div className="alert alert-info">
                <h6>Étapes suivantes :</h6>
                <ol className="mb-0">
                  <li>Sélectionnez les analyses à effectuer</li>
                  <li>Procédez aux examens médicaux</li>
                  <li>Saisissez les résultats obtenus</li>
                  <li>Confirmez le diagnostic</li>
                </ol>
              </div>

              <div className="alert alert-warning">
                <i className="fas fa-exclamation-triangle me-2"></i>
                <strong>Important :</strong> Ces analyses sont des recommandations basées sur l'IA. 
                La décision finale revient au médecin traitant.
              </div>
            </div>
          </div>

          <div className="card mt-3">
            <div className="card-body">
              <h6>Résumé :</h6>
              <ul className="list-unstyled">
                <li>
                  <i className="fas fa-user-injured text-primary me-2"></i>
                  <strong>Maladie :</strong> {disease.maladie}
                </li>
                <li>
                  <i className="fas fa-percentage text-success me-2"></i>
                  <strong>Confiance :</strong> {(disease.probabilite * 100).toFixed(1)}%
                </li>
                <li>
                  <i className="fas fa-flask text-info me-2"></i>
                  <strong>Analyses :</strong> {analysisItems.length} recommandées
                </li>
                <li>
                  <i className="fas fa-check-square text-warning me-2"></i>
                  <strong>Sélectionnées :</strong> {selectedAnalyses.length}
                </li>
              </ul>
            </div>
          </div>
        </div>
      </div>

      <div className="row mt-4">
        <div className="col-12">
          <div className="d-flex justify-content-between">
            <button
              className="btn btn-outline-secondary"
              onClick={onBack}
            >
              <i className="fas fa-arrow-left me-2"></i>
              Retour aux Prédictions
            </button>

            <button
              className="btn btn-primary"
              onClick={handleContinue}
              disabled={selectedAnalyses.length === 0}
            >
              Continuer avec ces Analyses
              <i className="fas fa-arrow-right ms-2"></i>
            </button>
          </div>
        </div>
      </div>

      <style jsx>{`
        .analysis-item {
          background: white;
          border: 1px solid #dee2e6;
          border-radius: 8px;
          padding: 1rem;
          margin-bottom: 1rem;
          transition: border-color 0.3s ease;
        }

        .analysis-item:hover {
          border-color: var(--primary-color);
        }

        .analysis-item .form-check-input:checked ~ .form-check-label {
          color: var(--primary-color);
        }

        .expected-result {
          margin-top: 0.5rem;
          padding: 0.5rem;
          background-color: #f8f9fa;
          border-radius: 4px;
        }

        .selected-analyses {
          display: flex;
          flex-wrap: wrap;
          gap: 0.5rem;
        }

        .analysis-tag {
          display: inline-flex;
          align-items: center;
          background-color: var(--primary-color);
          color: white;
          padding: 0.5rem 0.75rem;
          border-radius: 20px;
          font-size: 0.875rem;
        }

        .analysis-tag .btn-close {
          filter: invert(1) grayscale(100%) brightness(200%);
        }
      `}</style>
    </div>
  )
}

export default AnalysisRecommendations