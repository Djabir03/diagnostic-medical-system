import React from 'react'
import { Link, useLocation } from 'react-router-dom'
import { useModel } from '../../contexts/ModelContext'

function Navbar() {
  const location = useLocation()
  const { isLoaded, isLoading, progress } = useModel()

  const isActive = (path) => {
    return location.pathname === path ? 'active' : ''
  }

  return (
    <nav className="navbar navbar-expand-lg navbar-dark bg-primary sticky-top">
      <div className="container">
        <Link className="navbar-brand" to="/">
          <i className="fas fa-stethoscope me-2"></i>
          Diagnostic Médical
        </Link>

        <button 
          className="navbar-toggler" 
          type="button" 
          data-bs-toggle="collapse" 
          data-bs-target="#navbarNav"
          aria-controls="navbarNav" 
          aria-expanded="false" 
          aria-label="Toggle navigation"
        >
          <span className="navbar-toggler-icon"></span>
        </button>

        <div className="collapse navbar-collapse" id="navbarNav">
          <ul className="navbar-nav me-auto">
            <li className="nav-item">
              <Link className={`nav-link ${isActive('/')}`} to="/">
                <i className="fas fa-home me-1"></i>
                Accueil
              </Link>
            </li>
            <li className="nav-item">
              <Link className={`nav-link ${isActive('/diagnostic')}`} to="/diagnostic">
                <i className="fas fa-user-md me-1"></i>
                Diagnostic
              </Link>
            </li>
            <li className="nav-item">
              <Link className={`nav-link ${isActive('/demo')}`} to="/demo">
                <i className="fas fa-play-circle me-1"></i>
                Démo
              </Link>
            </li>
            <li className="nav-item">
              <Link className={`nav-link ${isActive('/about')}`} to="/about">
                <i className="fas fa-info-circle me-1"></i>
                À propos
              </Link>
            </li>
          </ul>

          <ul className="navbar-nav">
            <li className="nav-item">
              <span className="navbar-text">
                {isLoading ? (
                  <>
                    <span className="loading-spinner me-2"></span>
                    Chargement {progress}%
                  </>
                ) : isLoaded ? (
                  <>
                    <i className="fas fa-check-circle text-success me-2"></i>
                    Modèle prêt
                  </>
                ) : (
                  <>
                    <i className="fas fa-exclamation-triangle text-warning me-2"></i>
                    Modèle non chargé
                  </>
                )}
              </span>
            </li>
          </ul>
        </div>
      </div>
    </nav>
  )
}

export default Navbar