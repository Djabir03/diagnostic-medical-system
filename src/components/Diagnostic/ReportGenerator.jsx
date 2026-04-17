import React, { useState, useEffect } from 'react'
import { useModel } from '../../contexts/ModelContext'
import toast from 'react-hot-toast'

function ReportGenerator({ 
  symptoms, 
  predictions, 
  selectedDisease, 
  analysisResults, 
  confirmation, 
  onBack, 
  onRestart 
}) {
  const { generateReport } = useModel()
  const [report, setReport] = useState(null)
  const [isGenerating, setIsGenerating] = useState(false)

  useEffect(() => {
    const loadReport = async () => {
      setIsGenerating(true)
      try {
        const reportData = await generateReport()
        setReport(reportData.report)
      } catch (error) {
        toast.error('Erreur lors de la génération du rapport')
      } finally {
        setIsGenerating(false)
      }
    }

    loadReport()
  }, [generateReport])

  const handlePrint = () => {
    window.print()
  }

  const handleExport = () => {
    if (!report) return

    const reportContent = `
RAPPORT DE DIAGNOSTIC MÉDICAL
============================

${report}

---
Généré le ${new Date().toLocaleDateString('fr-FR')} à ${new Date().toLocaleTimeString('fr-FR')}
Système d'Aide au Diagnostic Médical - Version React
    `.trim()

    const blob = new Blob([reportContent], { type: 'text/plain;charset=utf-8' })
    const url = window.URL.createObjectURL(blob)
    const a = document.createElement('a')
    a.href = url
    a.download = `rapport-diagnostic-${new Date().toISOString().split('T')[0]}.txt`
    document.body.appendChild(a)
    a.click()
    document.body.removeChild(a)
    window.URL.revokeObjectURL(url)
    
    toast.success('Rapport exporté avec succès')
  }

  const formatDate = () => {
    return new Date().toLocaleDateString('fr-FR', {
      year: 'numeric',
      month: 'long',
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit'
    })
  }

  if (isGenerating) {
    return (
      <div className="card">
        <div className="card-body text-center py-5">
          <div className="loading-spinner mb-3"></div>
          <h5>Génération du rapport en cours...</h5>
          <p className="text-muted">Compilation des données de diagnostic...</p>
        </div>
      </div>
    )
  }

  return (
    <div className="report-generator">
      <div className="row">
        <div className="col-lg-8">
          <div className="card">
            <div className="card-header d-flex justify-content-between align-items-center">
              <h4 className="mb-0">
                <i className="fas fa-file-medical-alt me-2 text-primary"></i>
                Rapport de Diagnostic
              </h4>
              <div className="btn-group">
                <button
                  className="btn btn-outline-primary btn-sm"
                  onClick={handlePrint}
                  title="Imprimer le rapport"
                >
                  <i className="fas fa-print"></i>
                </button>
                <button
                  className="btn btn-outline-success btn-sm"
                  onClick={handleExport}
                  title="Exporter le rapport"
                >
                  <i className="fas fa-download"></i>
                </button>
              </div>
            </div>
            <div className="card-body">
              <div className="report-content" id="report-content">
                {/* En-tête du rapport */}
                <div className="report-header mb-4">
                  <div className="text-center">
                    <h2 className="text-primary">
                      <i className="fas fa-stethoscope me-2"></i>
                      RAPPORT DE DIAGNOSTIC MÉDICAL
                    </h2>
                    <p className="text-muted">
                      Généré le {formatDate()}
                    </p>
                  </div>
                </div>

                {/* Résumé exécutif */}
                <div className="report-section mb-4">
                  <h4 className="section-title">
                    <i className="fas fa-clipboard-check me-2 text-success"></i>
                    Résumé Exécutif
                  </h4>
                  <div className="alert alert-light border">
                    <div className="row">
                      <div className="col-md-6">
                        <strong>Diagnostic principal :</strong><br />
                        {selectedDisease.maladie}
                      </div>
                      <div className="col-md-6">
                        <strong>Niveau de confiance :</strong><br />
                        {confirmation ? 
                          `${(confirmation.score_confirmation * 100).toFixed(1)}% (confirmé)` :
                          `${(selectedDisease.probabilite * 100).toFixed(1)}% (initial)`
                        }
                      </div>
                    </div>
                  </div>
                </div>

                {/* Symptômes analysés */}
                <div className="report-section mb-4">
                  <h4 className="section-title">
                    <i className="fas fa-list-ul me-2 text-info"></i>
                    Symptômes Analysés
                  </h4>
                  <div className="symptoms-list">
                    {symptoms.map((symptom, index) => (
                      <span key={index} className="symptom-badge">
                        {symptom}
                      </span>
                    ))}
                  </div>
                  <p className="mt-2 text-muted">
                    <strong>Total :</strong> {symptoms.length} symptômes analysés
                  </p>
                </div>

                {/* Prédictions */}
                <div className="report-section mb-4">
                  <h4 className="section-title">
                    <i className="fas fa-chart-line me-2 text-warning"></i>
                    Prédictions du Système IA
                  </h4>
                  <div className="table-responsive">
                    <table className="table table-striped">
                      <thead>
                        <tr>
                          <th>Rang</th>
                          <th>Maladie</th>
                          <th>Probabilité</th>
                          <th>Statut</th>
                        </tr>
                      </thead>
                      <tbody>
                        {predictions.slice(0, 5).map((prediction, index) => (
                          <tr key={index} className={prediction.maladie === selectedDisease.maladie ? 'table-primary' : ''}>
                            <td>#{index + 1}</td>
                            <td>{prediction.maladie}</td>
                            <td>{(prediction.probabilite * 100).toFixed(1)}%</td>
                            <td>
                              {prediction.maladie === selectedDisease.maladie ? (
                                <span className="badge bg-primary">Sélectionné</span>
                              ) : (
                                <span className="badge bg-secondary">Alternative</span>
                              )}
                            </td>
                          </tr>
                        ))}
                      </tbody>
                    </table>
                  </div>
                </div>

                {/* Analyses effectuées */}
                <div className="report-section mb-4">
                  <h4 className="section-title">
                    <i className="fas fa-flask me-2 text-danger"></i>
                    Analyses Biologiques et Examens
                  </h4>
                  <div className="table-responsive">
                    <table className="table table-bordered">
                      <thead>
                        <tr>
                          <th>Analyse</th>
                          <th>Résultat</th>
                          <th>Interprétation</th>
                        </tr>
                      </thead>
                      <tbody>
                        {analysisResults.map((analysis, index) => (
                          <tr key={index}>
                            <td>{analysis}</td>
                            <td>
                              {confirmation?.analysisResults?.[analysis] || 'Non renseigné'}
                            </td>
                            <td>
                              {confirmation?.analyses_concordantes?.includes(analysis) ? (
                                <span className="badge bg-success">Concordant</span>
                              ) : confirmation?.analyses_discordantes?.includes(analysis) ? (
                                <span className="badge bg-warning">Discordant</span>
                              ) : (
                                <span className="badge bg-secondary">Non évalué</span>
                              )}
                            </td>
                          </tr>
                        ))}
                      </tbody>
                    </table>
                  </div>
                </div>

                {/* Confirmation du diagnostic */}
                {confirmation && (
                  <div className="report-section mb-4">
                    <h4 className="section-title">
                      <i className="fas fa-check-circle me-2 text-success"></i>
                      Confirmation du Diagnostic
                    </h4>
                    <div className={`alert alert-${confirmation.confirme ? 'success' : 'warning'}`}>
                      <div className="row align-items-center">
                        <div className="col-md-8">
                          <h5>
                            <i className={`fas fa-${confirmation.confirme ? 'check' : 'exclamation-triangle'} me-2`}></i>
                            Diagnostic {confirmation.confirme ? 'CONFIRMÉ' : 'NON CONFIRMÉ'}
                          </h5>
                          <p className="mb-0">
                            Score de confirmation : {(confirmation.score_confirmation * 100).toFixed(1)}%
                          </p>
                        </div>
                        <div className="col-md-4 text-end">
                          <div className="confidence-circle">
                            {(confirmation.score_confirmation * 100).toFixed(0)}%
                          </div>
                        </div>
                      </div>
                    </div>

                    {confirmation.recommandations && (
                      <div className="mt-3">
                        <h6>Recommandations :</h6>
                        <div className="alert alert-info">
                          {confirmation.recommandations}
                        </div>
                      </div>
                    )}
                  </div>
                )}

                {/* Rapport généré par l'IA */}
                {report && (
                  <div className="report-section mb-4">
                    <h4 className="section-title">
                      <i className="fas fa-robot me-2 text-primary"></i>
                      Analyse Détaillée (IA)
                    </h4>
                    <div className="ai-report">
                      <pre className="report-text">{report}</pre>
                    </div>
                  </div>
                )}

                {/* Avertissements */}
                <div className="report-section">
                  <h4 className="section-title">
                    <i className="fas fa-exclamation-triangle me-2 text-warning"></i>
                    Avertissements et Limitations
                  </h4>
                  <div className="alert alert-warning">
                    <ul className="mb-0">
                      <li>
                        Ce rapport est généré par un système d'aide au diagnostic basé sur l'intelligence artificielle.
                      </li>
                      <li>
                        Les résultats ne remplacent pas l'expertise médicale professionnelle.
                      </li>
                      <li>
                        Une validation par un médecin qualifié est requise avant toute décision médicale.
                      </li>
                      <li>
                        Le système est basé sur une base de données de 106 maladies avec une précision d'environ 85%.
                      </li>
                    </ul>
                  </div>
                </div>

                {/* Pied de page */}
                <div className="report-footer mt-4 pt-3 border-top">
                  <div className="row">
                    <div className="col-md-6">
                      <small className="text-muted">
                        <strong>Système :</strong> Diagnostic Médical IA v2.0<br />
                        <strong>Algorithme :</strong> Random Forest + TF-IDF<br />
                        <strong>Base de données :</strong> 106 maladies
                      </small>
                    </div>
                    <div className="col-md-6 text-end">
                      <small className="text-muted">
                        <strong>Généré le :</strong> {formatDate()}<br />
                        <strong>Interface :</strong> React + Flask<br />
                        <strong>ID Session :</strong> {Date.now().toString(36)}
                      </small>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>

        <div className="col-lg-4">
          <div className="card">
            <div className="card-header">
              <h5 className="mb-0">
                <i className="fas fa-tools me-2 text-info"></i>
                Actions
              </h5>
            </div>
            <div className="card-body">
              <div className="d-grid gap-2">
                <button
                  className="btn btn-primary"
                  onClick={handlePrint}
                >
                  <i className="fas fa-print me-2"></i>
                  Imprimer le Rapport
                </button>
                
                <button
                  className="btn btn-success"
                  onClick={handleExport}
                >
                  <i className="fas fa-download me-2"></i>
                  Exporter en Texte
                </button>
                
                <hr />
                
                <button
                  className="btn btn-warning"
                  onClick={onRestart}
                >
                  <i className="fas fa-redo me-2"></i>
                  Nouveau Diagnostic
                </button>
              </div>
            </div>
          </div>

          <div className="card mt-3">
            <div className="card-body">
              <h6>Résumé du Processus :</h6>
              <div className="process-summary">
                <div className="step completed">
                  <i className="fas fa-check-circle text-success me-2"></i>
                  Symptômes analysés ({symptoms.length})
                </div>
                <div className="step completed">
                  <i className="fas fa-check-circle text-success me-2"></i>
                  Prédictions générées ({predictions.length})
                </div>
                <div className="step completed">
                  <i className="fas fa-check-circle text-success me-2"></i>
                  Analyses recommandées ({analysisResults.length})
                </div>
                <div className="step completed">
                  <i className="fas fa-check-circle text-success me-2"></i>
                  Diagnostic {confirmation?.confirme ? 'confirmé' : 'évalué'}
                </div>
                <div className="step completed">
                  <i className="fas fa-check-circle text-success me-2"></i>
                  Rapport généré
                </div>
              </div>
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
              Retour à la Confirmation
            </button>

            <button
              className="btn btn-primary"
              onClick={onRestart}
            >
              <i className="fas fa-plus me-2"></i>
              Nouveau Diagnostic
            </button>
          </div>
        </div>
      </div>

      <style jsx>{`
        .report-content {
          font-family: 'Times New Roman', serif;
          line-height: 1.6;
        }

        .section-title {
          color: var(--primary-color);
          border-bottom: 2px solid #dee2e6;
          padding-bottom: 0.5rem;
          margin-bottom: 1rem;
        }

        .symptom-badge {
          display: inline-block;
          background-color: #e9ecef;
          color: #495057;
          padding: 0.25rem 0.5rem;
          margin: 0.25rem;
          border-radius: 15px;
          font-size: 0.875rem;
        }

        .ai-report {
          background-color: #f8f9fa;
          border: 1px solid #dee2e6;
          border-radius: 8px;
          padding: 1.5rem;
        }

        .report-text {
          white-space: pre-wrap;
          font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
          font-size: 0.9rem;
          line-height: 1.5;
          margin: 0;
        }

        .confidence-circle {
          width: 60px;
          height: 60px;
          border-radius: 50%;
          background-color: white;
          color: #333;
          display: flex;
          align-items: center;
          justify-content: center;
          font-weight: bold;
          font-size: 0.9rem;
          border: 3px solid currentColor;
        }

        .process-summary .step {
          padding: 0.5rem 0;
          border-bottom: 1px solid #eee;
        }

        .process-summary .step:last-child {
          border-bottom: none;
        }

        @media print {
          .btn, .card-header .btn-group, .no-print {
            display: none !important;
          }
          
          .card {
            border: none !important;
            box-shadow: none !important;
          }
          
          .report-content {
            font-size: 12pt;
          }
        }
      `}</style>
    </div>
  )
}

export default ReportGenerator