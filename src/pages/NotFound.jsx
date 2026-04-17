import React from 'react'
import { Link } from 'react-router-dom'

function NotFound() {
  return (
    <div className="not-found-page">
      <div className="container mt-5">
        <div className="row justify-content-center">
          <div className="col-md-6 text-center">
            <div className="error-content">
              <i className="fas fa-exclamation-triangle fa-5x text-warning mb-4"></i>
              <h1 className="display-1 fw-bold text-primary">404</h1>
              <h2 className="mb-4">Page non trouvée</h2>
              <p className="text-muted mb-4">
                Désolé, la page que vous recherchez n'existe pas ou a été déplacée.
              </p>
              <div className="d-flex gap-3 justify-content-center">
                <Link to="/" className="btn btn-primary">
                  <i className="fas fa-home me-2"></i>
                  Retour à l'accueil
                </Link>
                <Link to="/diagnostic" className="btn btn-outline-primary">
                  <i className="fas fa-user-md me-2"></i>
                  Diagnostic
                </Link>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}

export default NotFound