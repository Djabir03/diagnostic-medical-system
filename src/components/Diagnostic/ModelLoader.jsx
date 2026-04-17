import React from 'react'
import { useModel } from '../../contexts/ModelContext'

function ModelLoader() {
  const { progress, isLoading } = useModel()

  if (!isLoading) return null

  return (
    <div className="model-loader">
      <div className="card">
        <div className="card-body text-center py-5">
          <div className="mb-4">
            <i className="fas fa-brain fa-3x text-primary mb-3"></i>
            <h4>Chargement du Modèle IA</h4>
            <p className="text-muted">
              Initialisation du système de diagnostic médical...
            </p>
          </div>

          <div className="progress mb-3" style={{ height: '10px' }}>
            <div 
              className="progress-bar progress-bar-striped progress-bar-animated"
              role="progressbar"
              style={{ width: `${progress}%` }}
              aria-valuenow={progress}
              aria-valuemin="0"
              aria-valuemax="100"
            >
            </div>
          </div>

          <div className="row text-center">
            <div className="col-md-4">
              <div className="loading-step">
                <i className={`fas fa-database ${progress >= 30 ? 'text-success' : 'text-muted'}`}></i>
                <small className="d-block mt-1">Chargement des données</small>
              </div>
            </div>
            <div className="col-md-4">
              <div className="loading-step">
                <i className={`fas fa-cogs ${progress >= 70 ? 'text-success' : 'text-muted'}`}></i>
                <small className="d-block mt-1">Entraînement du modèle</small>
              </div>
            </div>
            <div className="col-md-4">
              <div className="loading-step">
                <i className={`fas fa-check-circle ${progress >= 100 ? 'text-success' : 'text-muted'}`}></i>
                <small className="d-block mt-1">Finalisation</small>
              </div>
            </div>
          </div>

          <p className="text-muted mt-3 mb-0">
            <strong>{progress}%</strong> - Veuillez patienter...
          </p>
        </div>
      </div>

      <style jsx>{`
        .loading-step {
          padding: 1rem;
        }

        .loading-step i {
          font-size: 1.5rem;
          transition: color 0.3s ease;
        }

        .loading-step small {
          font-weight: 500;
        }
      `}</style>
    </div>
  )
}

export default ModelLoader