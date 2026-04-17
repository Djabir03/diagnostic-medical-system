import React, { useState } from 'react'
import { useModel } from '../../contexts/ModelContext'
import toast from 'react-hot-toast'

function DiagnosisConfirmation({ disease, analysisResults, onComplete, onBack }) {
  const { confirmDiagnosis } = useModel()
  const [results, setResults] = useState({})
  const [isConfirming, setIsConfirming] = useState(false)
  const [confirmation, setConfirmation] = useState(null)

  const handleResultChange = (analysis, value) => {
    setResults(prev => ({
      ...prev,
      [analysis]: value
    }))
  }

  const handleConfirm = async () => {
    if (Object.keys(results).length === 0) {
      toast.error('Veuillez saisir au moins un résultat d\'analyse')
      return
    }

    setIsConfirming(true)
    try {
      const confirmationData = await confirmDiagnosis(disease.maladie, results)
      setConfirmation(confirmationData)
      toast.success('Diagnostic confirmé avec succès')
    } catch (error) {
      toast.error('Erreur lors de la confirmation du diagnostic')
    } finally {
      setIsConfirming(false)
    }
  }

  const handleComplete = () => {
    onComplete({
      ...confirmation,
      analysisResults: results
    })
  }

  const getConfidenceColor = (confidence) => {
    if (confidence >= 0.8) return 'success'
    if (confidence >= 0.6) return 'warning'
    if (confidence >= 0.4) return 'info'
    return 'secondary'
  }

  const getConfidenceText = (confidence) => {
    if (confidence >= 0.8) return 'Très probable'
    if (confidence >= 0.6) return 'Probable'
    if (confidence >= 0.4) return 'Possible'
    return 'Peu probable'
  }

  return (
    <div className="diagnosis-confirmation">
      <div className="row">
        <div className="col-lg-8">
          <div className="card">
            <div className="card-header">
              <h4 className="mb-0">
                <i className="fas fa-check-circle me-2 text-primary"></i>
                Confirmation du Diagnostic
              </h4>
            </div>
            <div className="card-body">
              <div className="mb-4">
                <h6>Diagnostic à confirmer :</h6>
                <div className="alert alert-info">
                  <div className="row align-items-center">
                    <div className="col-md-8">
                      <strong>{disease.maladie}</strong>
                      <br />
                      <small>Probabilité initiale : {(disease.probabilite * 100).toFixed(1)}%</small>
                    </div>
                    <div className="col-md-4 text-end">
                      <div className={`badge bg-${getConfidenceColor(disease.probabilite)} fs-6`}>
                        {getConfidenceText(disease.probabilite)}
                      </div>
                    </div>
                  </div>
                </div>
              </div>

              <div className="mb-4">
                <h6>Saisie des résultats d'analyses :</h6>
                <p className="text-muted mb-3">
                  Saisissez les résultats obtenus pour chaque analyse effectuée.
                </p>

                <div className="results-form">
                  {analysisResults.map((analysis, index) => (
                    <div key={index} className="mb-3">
                      <label className="form-label fw-bold">
                        {analysis}
                      </label>
                      <div className="row">
                        <div className="col-md-8">
                          <input
                            type="text"
                            className="form-control"
                            placeholder="Saisissez le résultat obtenu..."
                            value={results[analysis] || ''}
                            onChange={(e) => handleResultChange(analysis, e.target.value)}
                          />
                        </div>
                        <div className="col-md-4">
                          <select
                            className="form-select"
                            value={results[analysis] || ''}
                            onChange={(e) => handleResultChange(analysis, e.target.value)}
                          >
                            <option value="">Sélectionner...</option>
                            <option value="normal">Normal</option>
                            <option value="anormal">Anormal</option>
                            <option value="élevé">Élevé</option>
                            <option value="bas">Bas</option>
                            <option value="positif">Positif</option>
                            <option value="négatif">Négatif</option>
                            <option value="présent">Présent</option>
                            <option value="absent">Absent</option>
                          </select>
                        </div>
                      </div>
                    </div>
                  ))}
                </div>
              </div>

              <div className="mb-4">
                <button
                  className={`btn btn-success ${isConfirming ? 'btn-loading' : ''}`}
                  onClick={handleConfirm}
                  disabled={isConfirming || Object.keys(results).length === 0}
                >
                  {isConfirming ? (
                    <>
                      <span className="loading-spinner me-2"></span>
                      Confirmation en cours...
                    </>
                  ) : (
                    <>
                      <i className="fas fa-check me-2"></i>
                      Confirmer le Diagnostic
                    </>
                  )}
                </button>
              </div>

              {confirmation && (
                <div className="confirmation-results">
                  <h6>Résultats de la confirmation :</h6>
                  <div className={`alert alert-${getConfidenceColor(confirmation.score_confirmation)}`}>
                    <div className="row align-items-center">
                      <div className="col-md-8">
                        <h5 className="mb-1">
                          <i className="fas fa-check-circle me-2"></i>
                          Diagnostic {confirmation.confirme ? 'Confirmé' : 'Non Confirmé'}
                        </h5>
                        <p className="mb-0">
                          Score de confirmation : {(confirmation.score_confirmation * 100).toFixed(1)}%
                        </p>
                      </div>
                      <div className="col-md-4 text-end">
                        <div className="progress-circle bg-white text-dark">
                          {(confirmation.score_confirmation * 100).toFixed(0)}%
                        </div>
                      </div>
                    </div>
                  </div>

                  {confirmation.analyses_concordantes && confirmation.analyses_concordantes.length > 0 && (
                    <div className="mb-3">
                      <h6>Analyses concordantes :</h6>
                      <div className="concordant-analyses">
                        {confirmation.analyses_concordantes.map((analysis, index) => (
                          <span key={index} className="badge bg-success me-2 mb-2">
                            <i className="fas fa-check me-1"></i>
                            {analysis}
                          </span>
                        ))}
                      </div>
                    </div>
                  )}

                  {confirmation.analyses_discordantes && confirmation.analyses_discordantes.length > 0 && (
                    <div className="mb-3">
                      <h6>Analyses discordantes :</h6>
                      <div className="discordant-analyses">
                        {confirmation.analyses_discordantes.map((analysis, index) => (
                          <span key={index} className="badge bg-warning me-2 mb-2">
                            <i className="fas fa-exclamation me-1"></i>
                            {analysis}
                          </span>
                        ))}
                      </div>
                    </div>
                  )}

                  {confirmation.recommandations && (
                    <div className="mb-3">
                      <h6>Recommandations :</h6>
                      <div className="alert alert-info">
                        {confirmation.recommandations}
                      </div>
                    </div>
                  )}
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
                Guide de Saisie
              </h5>
            </div>
            <div className="card-body">
              <div className="alert alert-info">
                <h6>Types de résultats :</h6>
                <ul className="mb-0">
                  <li><strong>Normal/Anormal</strong> : Pour les valeurs de référence</li>
                  <li><strong>Élevé/Bas</strong> : Pour les valeurs numériques</li>
                  <li><strong>Positif/Négatif</strong> : Pour les tests de détection</li>
                  <li><strong>Présent/Absent</strong> : Pour les observations</li>
                </ul>
              </div>

              <div className="alert alert-warning">
                <i className="fas fa-exclamation-triangle me-2"></i>
                <strong>Important :</strong> Saisissez les résultats exacts obtenus 
                lors des analyses pour une confirmation précise.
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
                  <i className="fas fa-flask text-info me-2"></i>
                  <strong>Analyses :</strong> {analysisResults.length}
                </li>
                <li>
                  <i className="fas fa-keyboard text-warning me-2"></i>
                  <strong>Résultats saisis :</strong> {Object.keys(results).length}
                </li>
                {confirmation && (
                  <li>
                    <i className={`fas fa-${confirmation.confirme ? 'check' : 'times'} text-${confirmation.confirme ? 'success' : 'danger'} me-2`}></i>
                    <strong>Statut :</strong> {confirmation.confirme ? 'Confirmé' : 'Non confirmé'}
                  </li>
                )}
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
              Retour aux Analyses
            </button>

            {confirmation && (
              <button
                className="btn btn-primary"
                onClick={handleComplete}
              >
                Générer le Rapport
                <i className="fas fa-arrow-right ms-2"></i>
              </button>
            )}
          </div>
        </div>
      </div>

      <style jsx>{`
        .results-form .form-label {
          color: var(--primary-color);
        }

        .confirmation-results {
          border-top: 2px solid #dee2e6;
          padding-top: 1.5rem;
          margin-top: 1.5rem;
        }

        .concordant-analyses,
        .discordant-analyses {
          display: flex;
          flex-wrap: wrap;
        }

        .progress-circle {
          width: 60px;
          height: 60px;
          border-radius: 50%;
          display: flex;
          align-items: center;
          justify-content: center;
          font-weight: bold;
          font-size: 0.875rem;
        }
      `}</style>
    </div>
  )
}

export default DiagnosisConfirmation