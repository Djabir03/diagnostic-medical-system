import React from 'react'

function About() {
  return (
    <div className="about-page">
      <div className="container mt-4">
        <div className="row mb-4">
          <div className="col-12">
            <h1 className="display-6 fw-bold">
              <i className="fas fa-info-circle me-2 text-primary"></i>
              À propos du Système
            </h1>
            <p className="text-muted">
              Découvrez le fonctionnement et les capacités de notre système d'aide au diagnostic médical
            </p>
          </div>
        </div>

        <div className="row">
          <div className="col-lg-8">
            <div className="card mb-4">
              <div className="card-body">
                <h3>Description du Système</h3>
                <p>
                  Ce système d'aide au diagnostic médical utilise l'apprentissage automatique pour assister 
                  les médecins dans le processus de diagnostic. Il permet d'analyser les symptômes des patients, 
                  de prédire les maladies probables, et de suggérer des analyses médicales appropriées.
                </p>
                
                <h4 className="mt-4">Fonctionnalités Principales</h4>
                <div className="row">
                  <div className="col-md-6">
                    <ul className="list-unstyled">
                      <li className="mb-2">
                        <i className="fas fa-check text-success me-2"></i>
                        Analyse des symptômes
                      </li>
                      <li className="mb-2">
                        <i className="fas fa-check text-success me-2"></i>
                        Prédiction des maladies probables
                      </li>
                      <li className="mb-2">
                        <i className="fas fa-check text-success me-2"></i>
                        Recommandations d'analyses
                      </li>
                    </ul>
                  </div>
                  <div className="col-md-6">
                    <ul className="list-unstyled">
                      <li className="mb-2">
                        <i className="fas fa-check text-success me-2"></i>
                        Confirmation de diagnostic
                      </li>
                      <li className="mb-2">
                        <i className="fas fa-check text-success me-2"></i>
                        Génération de rapports
                      </li>
                      <li className="mb-2">
                        <i className="fas fa-check text-success me-2"></i>
                        Interface web moderne
                      </li>
                    </ul>
                  </div>
                </div>
              </div>
            </div>

            <div className="card mb-4">
              <div className="card-body">
                <h3>Algorithmes Utilisés</h3>
                
                <div className="algorithm-section mb-4">
                  <h5>
                    <i className="fas fa-brain me-2 text-primary"></i>
                    Vectorisation TF-IDF
                  </h5>
                  <p>
                    Transformation des symptômes en vecteurs numériques avec pondération par fréquence 
                    et rareté des termes. Gestion de la variabilité linguistique.
                  </p>
                </div>

                <div className="algorithm-section mb-4">
                  <h5>
                    <i className="fas fa-tree me-2 text-success"></i>
                    Random Forest Classifier
                  </h5>
                  <p>
                    Ensemble de 100 arbres de décision avec gestion du déséquilibre des classes 
                    et robustesse aux données bruitées.
                  </p>
                </div>

                <div className="algorithm-section">
                  <h5>
                    <i className="fas fa-chart-line me-2 text-warning"></i>
                    Système de Scoring
                  </h5>
                  <p>
                    Probabilités de prédiction avec scores de confiance pour la confirmation 
                    et seuils adaptatifs.
                  </p>
                </div>
              </div>
            </div>

            <div className="card">
              <div className="card-body">
                <h3>Architecture Technique</h3>
                <div className="row">
                  <div className="col-md-6">
                    <h5>Frontend</h5>
                    <ul>
                      <li>React 18 avec hooks</li>
                      <li>React Router pour la navigation</li>
                      <li>Bootstrap 5 pour le design</li>
                      <li>Axios pour les requêtes API</li>
                      <li>React Query pour la gestion d'état</li>
                    </ul>
                  </div>
                  <div className="col-md-6">
                    <h5>Backend</h5>
                    <ul>
                      <li>Flask (Python) pour l'API REST</li>
                      <li>Scikit-learn pour le ML</li>
                      <li>Pandas pour les données</li>
                      <li>NumPy pour les calculs</li>
                      <li>Joblib pour la sérialisation</li>
                    </ul>
                  </div>
                </div>
              </div>
            </div>
          </div>

          <div className="col-lg-4">
            <div className="card mb-4">
              <div className="card-body">
                <h5>
                  <i className="fas fa-database me-2 text-info"></i>
                  Base de Données
                </h5>
                <div className="stat-item text-center mb-3">
                  <h3 className="text-primary">106</h3>
                  <p className="text-muted mb-0">Maladies répertoriées</p>
                </div>
                <div className="stat-item text-center mb-3">
                  <h3 className="text-success">9</h3>
                  <p className="text-muted mb-0">Symptômes par maladie</p>
                </div>
                <div className="stat-item text-center">
                  <h3 className="text-warning">~85%</h3>
                  <p className="text-muted mb-0">Précision du modèle</p>
                </div>
              </div>
            </div>

            <div className="card mb-4">
              <div className="card-body">
                <h5>
                  <i className="fas fa-cogs me-2 text-success"></i>
                  Performance
                </h5>
                <ul className="list-unstyled">
                  <li className="mb-2">
                    <i className="fas fa-tachometer-alt text-primary me-2"></i>
                    Prédiction en temps réel
                  </li>
                  <li className="mb-2">
                    <i className="fas fa-memory text-info me-2"></i>
                    Cache intelligent
                  </li>
                  <li className="mb-2">
                    <i className="fas fa-mobile-alt text-success me-2"></i>
                    Interface responsive
                  </li>
                  <li className="mb-2">
                    <i className="fas fa-shield-alt text-warning me-2"></i>
                    Validation des données
                  </li>
                </ul>
              </div>
            </div>

            <div className="alert alert-warning">
              <h6>
                <i className="fas fa-exclamation-triangle me-2"></i>
                Avertissement Important
              </h6>
              <p className="mb-0">
                Ce système est un <strong>outil d'aide au diagnostic uniquement</strong>. 
                Il ne remplace pas l'expertise médicale professionnelle. 
                Les résultats doivent toujours être validés par un médecin qualifié.
              </p>
            </div>
          </div>
        </div>

        <div className="row mt-4">
          <div className="col-12">
            <div className="card bg-light">
              <div className="card-body">
                <h4 className="text-center mb-4">Exemples d'Utilisation</h4>
                <div className="row">
                  <div className="col-md-4">
                    <div className="example-case">
                      <h6>Cas Clinique 1: Paludisme</h6>
                      <p><strong>Symptômes:</strong> fièvre cyclique, frissons, sueurs, céphalées</p>
                      <p><strong>Prédiction:</strong> Paludisme (85.2%)</p>
                      <p><strong>Analyses:</strong> Frottis sanguin, TDR paludisme, NFS</p>
                    </div>
                  </div>
                  <div className="col-md-4">
                    <div className="example-case">
                      <h6>Cas Clinique 2: Pneumonie</h6>
                      <p><strong>Symptômes:</strong> fièvre, toux productive, dyspnée</p>
                      <p><strong>Prédiction:</strong> Pneumonie bactérienne (78.9%)</p>
                      <p><strong>Analyses:</strong> NFS, CRP, Radio thorax, ECBC</p>
                    </div>
                  </div>
                  <div className="col-md-4">
                    <div className="example-case">
                      <h6>Cas Clinique 3: Diabète</h6>
                      <p><strong>Symptômes:</strong> polyurie, polydipsie, amaigrissement</p>
                      <p><strong>Prédiction:</strong> Diabète de type 1 (82.1%)</p>
                      <p><strong>Analyses:</strong> Glycémie, HbA1c, Cétonurie</p>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <style jsx>{`
        .algorithm-section {
          padding: 1rem;
          background: #f8f9fa;
          border-radius: 8px;
          border-left: 4px solid var(--primary-color);
        }

        .example-case {
          padding: 1.5rem;
          background: white;
          border-radius: 8px;
          box-shadow: 0 2px 4px rgba(0,0,0,0.1);
          height: 100%;
        }

        .example-case h6 {
          color: var(--primary-color);
          margin-bottom: 1rem;
        }

        .example-case p {
          margin-bottom: 0.5rem;
          font-size: 0.9rem;
        }

        .stat-item h3 {
          font-size: 2.5rem;
          font-weight: bold;
          margin-bottom: 0;
        }
      `}</style>
    </div>
  )
}

export default About