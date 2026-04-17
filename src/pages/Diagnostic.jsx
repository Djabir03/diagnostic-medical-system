import React, { useState, useEffect } from 'react'
import { useModel } from '../contexts/ModelContext'
import ModelLoader from '../components/Diagnostic/ModelLoader'
import SymptomInput from '../components/Diagnostic/SymptomInput'
import PredictionResults from '../components/Diagnostic/PredictionResults'
import AnalysisRecommendations from '../components/Diagnostic/AnalysisRecommendations'
import DiagnosisConfirmation from '../components/Diagnostic/DiagnosisConfirmation'
import ReportGenerator from '../components/Diagnostic/ReportGenerator'
import toast from 'react-hot-toast'

function Diagnostic() {
  const { 
    isLoaded, 
    isLoading, 
    loadModel, 
    predictDiseases,
    lastPredictions,
    lastSymptoms
  } = useModel()

  const [currentStep, setCurrentStep] = useState(1)
  const [symptoms, setSymptoms] = useState([])
  const [predictions, setPredictions] = useState(null)
  const [selectedDisease, setSelectedDisease] = useState(null)
  const [analysisResults, setAnalysisResults] = useState({})
  const [confirmation, setConfirmation] = useState(null)
  const [isAnalyzing, setIsAnalyzing] = useState(false)

  // Charger le modèle au montage si nécessaire
  useEffect(() => {
    if (!isLoaded && !isLoading) {
      loadModel()
    }
  }, [isLoaded, isLoading, loadModel])

  // Restaurer les données de session si disponibles
  useEffect(() => {
    if (lastPredictions && lastSymptoms.length > 0) {
      setSymptoms(lastSymptoms)
      setPredictions(lastPredictions)
      setCurrentStep(2)
    }
  }, [lastPredictions, lastSymptoms])

  const handleSymptomsSubmit = async (symptomList) => {
    if (symptomList.length === 0) {
      toast.error('Veuillez saisir au moins un symptôme')
      return
    }

    setIsAnalyzing(true)
    try {
      const result = await predictDiseases(symptomList, true)
      setSymptoms(symptomList)
      setPredictions(result.predictions)
      setCurrentStep(2)
      
      toast.success(`${result.predictions.length} maladies analysées en ${result.prediction_time_ms}ms`)
    } catch (error) {
      toast.error('Erreur lors de l\'analyse des symptômes')
    } finally {
      setIsAnalyzing(false)
    }
  }

  const handleDiseaseSelect = (disease) => {
    setSelectedDisease(disease)
    setCurrentStep(3)
  }

  const handleAnalysisComplete = (results) => {
    setAnalysisResults(results)
    setCurrentStep(4)
  }

  const handleConfirmationComplete = (confirmationData) => {
    setConfirmation(confirmationData)
    setCurrentStep(5)
  }

  const handleRestart = () => {
    setCurrentStep(1)
    setSymptoms([])
    setPredictions(null)
    setSelectedDisease(null)
    setAnalysisResults({})
    setConfirmation(null)
  }

  const getStepClass = (step) => {
    if (step < currentStep) return 'completed'
    if (step === currentStep) return 'active'
    return 'pending'
  }

  if (!isLoaded && !isLoading) {
    return (
      <div className="container mt-4">
        <div className="alert alert-info">
          <h4>Modèle non chargé</h4>
          <p>Le modèle de diagnostic n'est pas encore chargé. Cliquez sur le bouton ci-dessous pour le charger.</p>
          <button className="btn btn-primary" onClick={loadModel}>
            <i className="fas fa-download me-2"></i>
            Charger le Modèle
          </button>
        </div>
      </div>
    )
  }

  return (
    <div className="diagnostic-page">
      <div className="container mt-4">
        {/* En-tête */}
        <div className="row mb-4">
          <div className="col-12">
            <div className="d-flex justify-content-between align-items-center">
              <div>
                <h1 className="display-6 fw-bold">
                  <i className="fas fa-user-md me-2 text-primary"></i>
                  Diagnostic Médical
                </h1>
                <p className="text-muted">
                  Analysez les symptômes et obtenez des recommandations de diagnostic
                </p>
              </div>
              {currentStep > 1 && (
                <button 
                  className="btn btn-outline-secondary"
                  onClick={handleRestart}
                >
                  <i className="fas fa-redo me-2"></i>
                  Nouveau Diagnostic
                </button>
              )}
            </div>
          </div>
        </div>

        {/* Indicateur de progression */}
        <div className="row mb-4">
          <div className="col-12">
            <div className="progress-steps">
              <div className="d-flex justify-content-between">
                <div className={`step ${getStepClass(1)}`}>
                  <div className="step-number">1</div>
                  <div className="step-label">Symptômes</div>
                </div>
                <div className={`step ${getStepClass(2)}`}>
                  <div className="step-number">2</div>
                  <div className="step-label">Prédictions</div>
                </div>
                <div className={`step ${getStepClass(3)}`}>
                  <div className="step-number">3</div>
                  <div className="step-label">Analyses</div>
                </div>
                <div className={`step ${getStepClass(4)}`}>
                  <div className="step-number">4</div>
                  <div className="step-label">Confirmation</div>
                </div>
                <div className={`step ${getStepClass(5)}`}>
                  <div className="step-number">5</div>
                  <div className="step-label">Rapport</div>
                </div>
              </div>
            </div>
          </div>
        </div>

        {/* Contenu principal */}
        <div className="row">
          <div className="col-12">
            {isLoading && <ModelLoader />}
            
            {isLoaded && (
              <>
                {currentStep === 1 && (
                  <SymptomInput 
                    onSubmit={handleSymptomsSubmit}
                    isLoading={isAnalyzing}
                    initialSymptoms={symptoms}
                  />
                )}

                {currentStep === 2 && predictions && (
                  <PredictionResults 
                    predictions={predictions}
                    symptoms={symptoms}
                    onDiseaseSelect={handleDiseaseSelect}
                    onBack={() => setCurrentStep(1)}
                  />
                )}

                {currentStep === 3 && selectedDisease && (
                  <AnalysisRecommendations 
                    disease={selectedDisease}
                    onComplete={handleAnalysisComplete}
                    onBack={() => setCurrentStep(2)}
                  />
                )}

                {currentStep === 4 && selectedDisease && (
                  <DiagnosisConfirmation 
                    disease={selectedDisease}
                    analysisResults={analysisResults}
                    onComplete={handleConfirmationComplete}
                    onBack={() => setCurrentStep(3)}
                  />
                )}

                {currentStep === 5 && (
                  <ReportGenerator 
                    symptoms={symptoms}
                    predictions={predictions}
                    selectedDisease={selectedDisease}
                    analysisResults={analysisResults}
                    confirmation={confirmation}
                    onBack={() => setCurrentStep(4)}
                    onRestart={handleRestart}
                  />
                )}
              </>
            )}
          </div>
        </div>
      </div>

      <style jsx>{`
        .progress-steps {
          background: white;
          padding: 2rem;
          border-radius: 10px;
          box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }

        .step {
          text-align: center;
          position: relative;
          flex: 1;
        }

        .step:not(:last-child)::after {
          content: '';
          position: absolute;
          top: 20px;
          right: -50%;
          width: 100%;
          height: 2px;
          background: #dee2e6;
          z-index: 1;
        }

        .step.completed:not(:last-child)::after,
        .step.active:not(:last-child)::after {
          background: var(--primary-color);
        }

        .step-number {
          width: 40px;
          height: 40px;
          border-radius: 50%;
          display: flex;
          align-items: center;
          justify-content: center;
          margin: 0 auto 0.5rem;
          font-weight: bold;
          position: relative;
          z-index: 2;
          background: #dee2e6;
          color: #6c757d;
        }

        .step.active .step-number {
          background: var(--primary-color);
          color: white;
        }

        .step.completed .step-number {
          background: var(--success-color);
          color: white;
        }

        .step-label {
          font-size: 0.875rem;
          font-weight: 500;
          color: #6c757d;
        }

        .step.active .step-label {
          color: var(--primary-color);
        }

        .step.completed .step-label {
          color: var(--success-color);
        }
      `}</style>
    </div>
  )
}

export default Diagnostic