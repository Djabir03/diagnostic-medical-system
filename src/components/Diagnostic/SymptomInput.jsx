import React, { useState, useEffect } from 'react'
import Select from 'react-select'
import { apiService } from '../../services/apiService'
import toast from 'react-hot-toast'

function SymptomInput({ onSubmit, isLoading, initialSymptoms = [] }) {
  const [symptoms, setSymptoms] = useState(initialSymptoms)
  const [symptomOptions, setSymptomOptions] = useState([])
  const [isLoadingOptions, setIsLoadingOptions] = useState(false)
  const [manualSymptom, setManualSymptom] = useState('')

  // Charger les options de symptômes
  useEffect(() => {
    const loadSymptomOptions = async () => {
      setIsLoadingOptions(true)
      try {
        const data = await apiService.getSymptoms()
        const options = data.symptoms.map(symptom => ({
          value: symptom,
          label: symptom.charAt(0).toUpperCase() + symptom.slice(1)
        }))
        setSymptomOptions(options)
      } catch (error) {
        console.error('Erreur lors du chargement des symptômes:', error)
        toast.error('Erreur lors du chargement des suggestions de symptômes')
      } finally {
        setIsLoadingOptions(false)
      }
    }

    loadSymptomOptions()
  }, [])

  const handleSymptomChange = (selectedOptions) => {
    const selectedSymptoms = selectedOptions ? selectedOptions.map(option => option.value) : []
    setSymptoms(selectedSymptoms)
  }

  const handleAddManualSymptom = () => {
    if (manualSymptom.trim() && !symptoms.includes(manualSymptom.trim())) {
      const newSymptoms = [...symptoms, manualSymptom.trim()]
      setSymptoms(newSymptoms)
      setManualSymptom('')
    }
  }

  const handleRemoveSymptom = (symptomToRemove) => {
    setSymptoms(symptoms.filter(symptom => symptom !== symptomToRemove))
  }

  const handleSubmit = (e) => {
    e.preventDefault()
    if (symptoms.length === 0) {
      toast.error('Veuillez saisir au moins un symptôme')
      return
    }
    onSubmit(symptoms)
  }

  const handleKeyPress = (e) => {
    if (e.key === 'Enter') {
      e.preventDefault()
      handleAddManualSymptom()
    }
  }

  // Exemples de symptômes courants
  const commonSymptoms = [
    'fièvre', 'céphalées', 'fatigue', 'toux', 'douleurs abdominales',
    'nausées', 'vomissements', 'diarrhée', 'constipation', 'dyspnée'
  ]

  const selectedOptions = symptoms.map(symptom => ({
    value: symptom,
    label: symptom.charAt(0).toUpperCase() + symptom.slice(1)
  }))

  return (
    <div className="symptom-input">
      <div className="card">
        <div className="card-header">
          <h4 className="mb-0">
            <i className="fas fa-clipboard-list me-2 text-primary"></i>
            Saisie des Symptômes
          </h4>
        </div>
        <div className="card-body">
          <form onSubmit={handleSubmit}>
            <div className="mb-4">
              <label className="form-label fw-bold">
                Sélectionnez ou saisissez les symptômes observés :
              </label>
              
              <Select
                isMulti
                value={selectedOptions}
                onChange={handleSymptomChange}
                options={symptomOptions}
                className="react-select-container mb-3"
                classNamePrefix="react-select"
                placeholder="Rechercher et sélectionner des symptômes..."
                noOptionsMessage={() => "Aucun symptôme trouvé"}
                loadingMessage={() => "Chargement..."}
                isLoading={isLoadingOptions}
                isClearable
                isSearchable
              />

              <div className="row">
                <div className="col-md-8">
                  <input
                    type="text"
                    className="form-control"
                    placeholder="Ou saisissez un symptôme manuellement..."
                    value={manualSymptom}
                    onChange={(e) => setManualSymptom(e.target.value)}
                    onKeyPress={handleKeyPress}
                  />
                </div>
                <div className="col-md-4">
                  <button
                    type="button"
                    className="btn btn-outline-primary w-100"
                    onClick={handleAddManualSymptom}
                    disabled={!manualSymptom.trim()}
                  >
                    <i className="fas fa-plus me-2"></i>
                    Ajouter
                  </button>
                </div>
              </div>
            </div>

            {/* Symptômes sélectionnés */}
            {symptoms.length > 0 && (
              <div className="mb-4">
                <label className="form-label fw-bold">
                  Symptômes sélectionnés ({symptoms.length}) :
                </label>
                <div className="selected-symptoms">
                  {symptoms.map((symptom, index) => (
                    <span key={index} className="symptom-tag selected">
                      {symptom}
                      <button
                        type="button"
                        className="btn-close btn-close-white ms-2"
                        aria-label="Supprimer"
                        onClick={() => handleRemoveSymptom(symptom)}
                        style={{ fontSize: '0.7rem' }}
                      ></button>
                    </span>
                  ))}
                </div>
              </div>
            )}

            {/* Suggestions de symptômes courants */}
            <div className="mb-4">
              <label className="form-label fw-bold">
                Symptômes courants (cliquez pour ajouter) :
              </label>
              <div className="common-symptoms">
                {commonSymptoms.map((symptom, index) => (
                  <button
                    key={index}
                    type="button"
                    className={`symptom-tag ${symptoms.includes(symptom) ? 'selected' : ''}`}
                    onClick={() => {
                      if (!symptoms.includes(symptom)) {
                        setSymptoms([...symptoms, symptom])
                      }
                    }}
                    disabled={symptoms.includes(symptom)}
                  >
                    {symptom}
                    {symptoms.includes(symptom) && (
                      <i className="fas fa-check ms-2"></i>
                    )}
                  </button>
                ))}
              </div>
            </div>

            <div className="d-grid">
              <button
                type="submit"
                className={`btn btn-primary btn-lg ${isLoading ? 'btn-loading' : ''}`}
                disabled={isLoading || symptoms.length === 0}
              >
                {isLoading ? (
                  <>
                    <span className="loading-spinner me-2"></span>
                    Analyse en cours...
                  </>
                ) : (
                  <>
                    <i className="fas fa-search me-2"></i>
                    Analyser les Symptômes ({symptoms.length})
                  </>
                )}
              </button>
            </div>
          </form>
        </div>
      </div>

      <style jsx>{`
        .selected-symptoms,
        .common-symptoms {
          display: flex;
          flex-wrap: wrap;
          gap: 0.5rem;
        }

        .symptom-tag {
          display: inline-flex;
          align-items: center;
          background-color: var(--light-color);
          color: var(--dark-color);
          padding: 0.5rem 0.75rem;
          border-radius: 20px;
          font-size: 0.875rem;
          border: 1px solid #dee2e6;
          cursor: pointer;
          transition: all 0.3s ease;
        }

        .symptom-tag:hover:not(.selected):not(:disabled) {
          background-color: #e9ecef;
          border-color: var(--primary-color);
        }

        .symptom-tag.selected {
          background-color: var(--primary-color);
          color: white;
          border-color: var(--primary-color);
        }

        .symptom-tag:disabled {
          opacity: 0.6;
          cursor: not-allowed;
        }

        .btn-close-white {
          filter: invert(1) grayscale(100%) brightness(200%);
        }
      `}</style>
    </div>
  )
}

export default SymptomInput