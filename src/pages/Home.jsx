import React from 'react'
import { Link } from 'react-router-dom'
import { useModel } from '../contexts/ModelContext'

function Home() {
  const { isLoaded, loadModel, isLoading } = useModel()

  const handleStartDiagnostic = () => {
    if (!isLoaded && !isLoading) {
      loadModel()
    }
  }

  return (
    <div className="home-page">
      {/* Hero Section */}
      <section className="hero-section">
        <div className="container">
          <div className="row align-items-center">
            <div className="col-lg-8">
              <h1 className="display-4 fw-bold mb-4 fade-in">
                <i className="fas fa-stethoscope me-3"></i>
                Système d'Aide au Diagnostic Médical
              </h1>
              <p className="lead mb-4 fade-in">
                Utilisez l'intelligence artificielle pour analyser les symptômes, 
                prédire les maladies probables et obtenir des recommandations d'analyses médicales.
              </p>
              <div className="d-flex gap-3 fade-in">
                <Link 
                  to="/diagnostic" 
                  className="btn btn-light btn-lg"
                  onClick={handleStartDiagnostic}
                >
                  <i className="fas fa-user-md me-2"></i>
                  Commencer le Diagnostic
                </Link>
                <Link to="/demo" className="btn btn-outline-light btn-lg">
                  <i className="fas fa-play-circle me-2"></i>
                  Voir la Démo
                </Link>
              </div>
            </div>
            <div className="col-lg-4 text-center">
              <i className="fas fa-heartbeat display-1 opacity-75"></i>
            </div>
          </div>
        </div>
      </section>

      <div className="container">
        {/* Features Section */}
        <section className="py-5">
          <div className="row">
            <div className="col-12 text-center mb-5">
              <h2 className="display-6 fw-bold">
                <i className="fas fa-cogs me-2 text-primary"></i>
                Fonctionnalités Principales
              </h2>
            </div>
          </div>
          
          <div className="row g-4">
            <div className="col-md-6 col-lg-3">
              <div className="card feature-card h-100 text-center">
                <div className="card-body">
                  <div className="feature-icon">
                    <i className="fas fa-search-plus text-primary"></i>
                  </div>
                  <h5 className="card-title">Analyse des Symptômes</h5>
                  <p className="card-text">
                    Saisissez les symptômes du patient et obtenez une liste de maladies probables 
                    avec leurs scores de confiance.
                  </p>
                </div>
              </div>
            </div>
            
            <div className="col-md-6 col-lg-3">
              <div className="card feature-card h-100 text-center">
                <div className="card-body">
                  <div className="feature-icon">
                    <i className="fas fa-flask text-success"></i>
                  </div>
                  <h5 className="card-title">Analyses Recommandées</h5>
                  <p className="card-text">
                    Recevez des suggestions d'analyses biologiques et d'examens 
                    appropriés pour chaque maladie suspectée.
                  </p>
                </div>
              </div>
            </div>
            
            <div className="col-md-6 col-lg-3">
              <div className="card feature-card h-100 text-center">
                <div className="card-body">
                  <div className="feature-icon">
                    <i className="fas fa-check-circle text-warning"></i>
                  </div>
                  <h5 className="card-title">Confirmation de Diagnostic</h5>
                  <p className="card-text">
                    Validez le diagnostic en saisissant les résultats d'analyses 
                    et obtenez un score de confiance.
                  </p>
                </div>
              </div>
            </div>
            
            <div className="col-md-6 col-lg-3">
              <div className="card feature-card h-100 text-center">
                <div className="card-body">
                  <div className="feature-icon">
                    <i className="fas fa-file-medical-alt text-info"></i>
                  </div>
                  <h5 className="card-title">Rapports Complets</h5>
                  <p className="card-text">
                    Générez des rapports détaillés incluant symptômes, diagnostics 
                    et recommandations pour le dossier patient.
                  </p>
                </div>
              </div>
            </div>
          </div>
        </section>

        {/* Statistics Section */}
        <section className="py-5">
          <div className="card bg-light">
            <div className="card-body">
              <h3 className="text-center mb-4">
                <i className="fas fa-chart-bar me-2 text-primary"></i>
                Performance du Système
              </h3>
              <div className="row text-center">
                <div className="col-md-3 mb-3">
                  <div className="stat-item">
                    <h2 className="text-primary fw-bold">85%</h2>
                    <p className="text-muted">Précision du Modèle</p>
                  </div>
                </div>
                <div className="col-md-3 mb-3">
                  <div className="stat-item">
                    <h2 className="text-success fw-bold">106</h2>
                    <p className="text-muted">Maladies Répertoriées</p>
                  </div>
                </div>
                <div className="col-md-3 mb-3">
                  <div className="stat-item">
                    <h2 className="text-warning fw-bold">9</h2>
                    <p className="text-muted">Symptômes par Maladie</p>
                  </div>
                </div>
                <div className="col-md-3 mb-3">
                  <div className="stat-item">
                    <h2 className="text-info fw-bold">ML</h2>
                    <p className="text-muted">Intelligence Artificielle</p>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </section>

        {/* How it Works Section */}
        <section className="py-5">
          <div className="row">
            <div className="col-12 text-center mb-5">
              <h2 className="display-6 fw-bold">
                <i className="fas fa-cog me-2 text-primary"></i>
                Comment ça Fonctionne
              </h2>
            </div>
          </div>
          
          <div className="timeline">
            <div className="timeline-item">
              <div className="timeline-marker bg-primary">1</div>
              <div className="timeline-content">
                <h5>Saisie des Symptômes</h5>
                <p>Entrez les symptômes observés chez le patient dans l'interface dédiée.</p>
              </div>
            </div>
            
            <div className="timeline-item">
              <div className="timeline-marker bg-success">2</div>
              <div className="timeline-content">
                <h5>Analyse par IA</h5>
                <p>Le système utilise des algorithmes de Machine Learning pour analyser les symptômes.</p>
              </div>
            </div>
            
            <div className="timeline-item">
              <div className="timeline-marker bg-warning">3</div>
              <div className="timeline-content">
                <h5>Prédiction des Maladies</h5>
                <p>Obtenez une liste de maladies probables classées par ordre de probabilité.</p>
              </div>
            </div>
            
            <div className="timeline-item">
              <div className="timeline-marker bg-info">4</div>
              <div className="timeline-content">
                <h5>Recommandations et Confirmation</h5>
                <p>Recevez des analyses recommandées et confirmez le diagnostic avec les résultats.</p>
              </div>
            </div>
          </div>
        </section>

        {/* Warning Section */}
        <section className="py-3">
          <div className="alert alert-warning border-warning">
            <div className="row align-items-center">
              <div className="col-md-1 text-center">
                <i className="fas fa-exclamation-triangle fa-2x"></i>
              </div>
              <div className="col-md-11">
                <h5 className="alert-heading mb-2">
                  <strong>Avertissement Important</strong>
                </h5>
                <p className="mb-0">
                  Ce système est un <strong>outil d'aide au diagnostic uniquement</strong>. 
                  Il ne remplace pas l'expertise médicale professionnelle. 
                  Les résultats doivent toujours être validés par un médecin qualifié 
                  avant toute décision médicale.
                </p>
              </div>
            </div>
          </div>
        </section>
      </div>
    </div>
  )
}

export default Home