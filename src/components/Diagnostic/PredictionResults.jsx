import React, { useState } from 'react'

function PredictionResults({ predictions, symptoms, onDiseaseSelect, onBack }) {
  const [selectedDisease, setSelectedDisease] = useState(null)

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

  const handleDiseaseClick = (disease) => {
    setSelectedDisease(disease)
  }

  const handleContinue = () => {
    if (selectedDisease) {
      onDiseaseSelect(selectedDisease)
    }
  }

  return (
    <div className="prediction-results">
      <div className="row">
        <div className="col-lg-8">
          <div className="card">
            <div className="card-header">
              <h4 className="mb-0">
                <i className="fas fa-chart-line me-2 text-primary"></i>
                Résultats de l'Analyse
              </h4>
            </div>
            <div className="card-body">
              <div className="mb-3">
                <h6>Symptômes analysés :</h6>
                <div className="symptoms-display">
                  {symptoms.map((symptom, index) => (
                    <span key={index} className="symptom-tag">
                      {symptom}
                    </span>
                  ))}
                </div>
              </div>

              <h6 className="mb-3">
                Maladies probables ({predictions.length} résultats) :
              </h6>

              <div className="predictions-list">
                {predictions.map((prediction, index) => (
                  <div
                    key={index}
                    className={`prediction-card card mb-3 ${
                      selectedDisease?.maladie === prediction.maladie ? 'selected' : ''
                    }`}
                    onClick={() => handleDiseaseClick(prediction)}
                    style={{ cursor: 'pointer' }}
                  >
                    <div className="card-body">
                      <div className="row align-items-center">
                        <div className="col-md-1 text-center">
                          <div className={`progress-circle bg-${getConfidenceColor(prediction.probabilite)}`}>
                            #{index + 1}
                          </div>
                        </div>
                        
                        <div className="col-md-6">
                          <h5 className="card-title mb-1">
                            {prediction.maladie}
                          </h5>
                          <p className="card-text text-muted mb-0">
                            {getConfidenceText(prediction.probabilite)}
                          </p>
                        </div>
                        
                        <div className="col-md-4">
                          <div className="confidence-display">
                            <div className="confidence-bar">
                              <div
                                className={`confidence-fill bg-${getConfidenceColor(prediction.probabilite)}`}
                                style={{ width: `${prediction.probabilite * 100}%` }}
                              ></div>
                            </div>
                            <small className="text-muted">
                              {(prediction.probabilite * 100).toFixed(1)}% de confiance
                            </small>
                          </div>
                        </div>
                        
                        <div className="col-md-1 text-center">
                          {selectedDisease?.maladie === prediction.maladie && (
                            <i className="fas fa-check-circle text-success fa-lg"></i>
                          )}
                        </div>
                      </div>
                    </div>
                  </div>
                ))}
              </div>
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
                <h6>Comment interpréter les résultats :</h6>
                <ul className="mb-0">
                  <li><strong>Très probable (≥80%)</strong> : Diagnostic fortement suggéré</li>
                  <li><strong>Probable (≥60%)</strong> : Diagnostic à considérer</li>
                  <li><strong>Possible (≥40%)</strong> : Diagnostic possible</li>
                  <li><strong>Peu probable (&lt;40%)</strong> : Diagnostic peu probable</li>
                </ul>
              </div>

              {selectedDisease && (
                <div className="alert alert-success">
                  <h6>Maladie sélectionnée :</h6>
                  <p className="mb-2">
                    <strong>{selectedDisease.maladie}</strong>
                  </p>
                  <p className="mb-0">
                    Confiance : {(selectedDisease.probabilite * 100).toFixed(1)}%
                  </p>
                </div>
              )}

              <div className="alert alert-warning">
                <i className="fas fa-exclamation-triangle me-2"></i>
                <strong>Important :</strong> Ces résultats sont des suggestions basées sur l'IA. 
                Une validation médicale professionnelle est requise.
              </div>
            </div>
          </div>

          <div className="card mt-3">
            <div className="card-body">
              <h6>Étapes suivantes :</h6>
              <ol>
                <li>Sélectionnez une maladie probable</li>
                <li>Consultez les analyses recommandées</li>
                <li>Confirmez le diagnostic avec les résultats</li>
                <li>Générez un rapport complet</li>
              </ol>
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
              Modifier les Symptômes
            </button>

            <button
              className="btn btn-primary"
              onClick={handleContinue}
              disabled={!selectedDisease}
            >
              Continuer avec cette Maladie
              <i className="fas fa-arrow-right ms-2"></i>
            </button>
          </div>
        </div>
      </div>

      <style jsx>{`
        .symptoms-display {
          display: flex;
          flex-wrap: wrap;
          gap: 0.5rem;
          margin-bottom: 1rem;
        }

        .prediction-card {
          transition: all 0.3s ease;
          border: 2px solid transparent;
        }

        .prediction-card:hover {
          box-shadow: 0 4px 15px rgba(0,0,0,0.1);
          transform: translateY(-2px);
        }

        .prediction-card.selected {
          border-color: var(--success-color);
          background-color: #f8fff8;
        }

        .confidence-display {
          text-align: center;
        }

        .confidence-bar {
          height: 8px;
          background-color: #e9ecef;
          border-radius: 4px;
          overflow: hidden;
          margin-bottom: 0.5rem;
        }

        .confidence-fill {
          height: 100%;
          transition: width 0.5s ease;
          border-radius: 4px;
        }

        .progress-circle {
          width: 50px;
          height: 50px;
          border-radius: 50%;
          display: flex;
          align-items: center;
          justify-content: center;
          font-weight: bold;
          color: white;
          font-size: 0.875rem;
        }
      `}</style>
    </div>
  )
}

export default PredictionResults