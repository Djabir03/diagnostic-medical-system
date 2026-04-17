import React from 'react'

function Footer() {
  const currentYear = new Date().getFullYear()

  return (
    <footer className="footer bg-dark text-white mt-5">
      <div className="container">
        <div className="row">
          <div className="col-md-6">
            <h5>
              <i className="fas fa-stethoscope me-2"></i>
              Système de Diagnostic Médical
            </h5>
            <p className="mb-2">
              Outil d'aide au diagnostic utilisant l'intelligence artificielle 
              pour analyser les symptômes et suggérer des diagnostics probables.
            </p>
            <div className="alert alert-warning alert-sm mb-0">
              <i className="fas fa-exclamation-triangle me-2"></i>
              <strong>Avertissement :</strong> Outil d'aide uniquement. 
              Validation médicale requise.
            </div>
          </div>
          
          <div className="col-md-3">
            <h6>Fonctionnalités</h6>
            <ul className="list-unstyled">
              <li>
                <i className="fas fa-check me-2 text-success"></i>
                Analyse des symptômes
              </li>
              <li>
                <i className="fas fa-check me-2 text-success"></i>
                Prédiction des maladies
              </li>
              <li>
                <i className="fas fa-check me-2 text-success"></i>
                Analyses recommandées
              </li>
              <li>
                <i className="fas fa-check me-2 text-success"></i>
                Confirmation de diagnostic
              </li>
              <li>
                <i className="fas fa-check me-2 text-success"></i>
                Génération de rapports
              </li>
            </ul>
          </div>
          
          <div className="col-md-3">
            <h6>Statistiques</h6>
            <ul className="list-unstyled">
              <li>
                <i className="fas fa-database me-2 text-info"></i>
                106 maladies répertoriées
              </li>
              <li>
                <i className="fas fa-brain me-2 text-info"></i>
                IA avec Random Forest
              </li>
              <li>
                <i className="fas fa-chart-line me-2 text-info"></i>
                Précision ~85%
              </li>
              <li>
                <i className="fas fa-flask me-2 text-info"></i>
                Analyses biologiques
              </li>
            </ul>
          </div>
        </div>
        
        <hr className="my-4" />
        
        <div className="row align-items-center">
          <div className="col-md-6">
            <p className="mb-0">
              © {currentYear} Système de Diagnostic Médical. 
              Développé à des fins éducatives et de recherche.
            </p>
          </div>
          <div className="col-md-6 text-md-end">
            <small className="text-muted">
              <i className="fas fa-code me-1"></i>
              Propulsé par React & Flask
            </small>
          </div>
        </div>
      </div>
    </footer>
  )
}

export default Footer