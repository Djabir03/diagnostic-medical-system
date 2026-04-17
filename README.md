# 🏥 Système d'Aide au Diagnostic Médical
### Application Full-Stack React + Python avec Intelligence Artificielle

[![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![React](https://img.shields.io/badge/React-18.2+-61DAFB.svg)](https://reactjs.org/)
[![Flask](https://img.shields.io/badge/Flask-3.0+-green.svg)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## 🎯 Description

Ce système d'aide au diagnostic médical utilise l'**apprentissage automatique** et une **interface React moderne** pour assister les professionnels de santé dans le processus de diagnostic. Il combine un backend Python avec Machine Learning et un frontend React interactif pour analyser les symptômes, prédire les maladies probables, et suggérer des analyses médicales appropriées.

## ✨ Aperçu

![Interface de diagnostic](https://via.placeholder.com/800x400/0066cc/ffffff?text=Interface+de+Diagnostic+Médical)

### 🚀 **Démo en ligne** : [Voir la démo](https://your-demo-link.com)

## 🌟 Fonctionnalités Principales

### 🔬 **Intelligence Artificielle**
- **Analyse des symptômes** avec algorithmes de Machine Learning
- **Prédiction de maladies** avec scores de confiance (Random Forest + TF-IDF)
- **Base de données** de 100+ maladies avec symptômes associés

### 💻 **Interface Moderne React**
- **Interface utilisateur intuitive** avec React 18 et Bootstrap
- **Workflow en 5 étapes** : Symptômes → Prédictions → Analyses → Confirmation → Rapport
- **Temps réel** avec notifications et indicateurs de progression
- **Responsive design** pour tous les appareils

### 🏥 **Fonctionnalités Médicales**
- **Recommandations d'analyses** biologiques et examens appropriés
- **Confirmation de diagnostic** basée sur les résultats d'analyses
- **Génération de rapports** complets avec historique
- **Cache intelligent** pour des performances optimales

## 🛠️ Stack Technique

### **Backend (Python)**
- **Flask** - Framework web
- **scikit-learn** - Machine Learning
- **pandas & numpy** - Manipulation de données
- **TF-IDF + Random Forest** - Algorithmes de prédiction

### **Frontend (React)**
- **React 18** avec hooks et context
- **Vite** - Build tool moderne
- **React Router** - Navigation
- **Bootstrap 5** - Interface utilisateur
- **Axios** - Requêtes API
- **React Query** - Gestion des données

## 📁 Structure du Projet

```
diagnostic-medical-system/
├── 🐍 Backend Python
│   ├── app_fixed.py                    # Serveur Flask principal
│   ├── diagnostic_medical_system.py   # Système ML principal
│   ├── interface_diagnostic.py        # Interface GUI (Tkinter)
│   └── requirements.txt               # Dépendances Python
│
├── ⚛️ Frontend React
│   ├── src/
│   │   ├── components/                # Composants React
│   │   │   ├── Diagnostic/           # Composants de diagnostic
│   │   │   └── Layout/               # Composants de mise en page
│   │   ├── pages/                    # Pages de l'application
│   │   ├── services/                 # Services API
│   │   └── contexts/                 # Contexts React
│   ├── package.json                  # Dépendances Node.js
│   └── vite.config.js               # Configuration Vite
│
├── 📊 Données
│   ├── 100_maladies_symptomes_complets (1).csv
│   └── 100_maladies_analyses_resultats.csv
│
├── 📚 Documentation
│   ├── README.md                     # Ce fichier
│   ├── GUIDE_INSTALLATION.md         # Guide d'installation complet
│   └── PROJET_COMPLET.md            # Documentation technique
│
└── 🚀 Scripts de lancement
    ├── lancer_interface.py           # Interface GUI
    ├── lancer_demo.py               # Démonstration
    └── lancer_web_optimise.py       # Version web optimisée
```

## 🚀 Installation Rapide

### **Prérequis**
- Python 3.7+ ([Télécharger](https://www.python.org/downloads/))
- Node.js 16+ ([Télécharger](https://nodejs.org/))
- Git ([Télécharger](https://git-scm.com/))

### **Installation en 4 étapes**

```bash
# 1. Cloner le repository
git clone https://github.com/votre-username/diagnostic-medical-system.git
cd diagnostic-medical-system

# 2. Backend Python - Créer environnement virtuel
python -m venv venv
source venv/bin/activate  # Linux/macOS
# ou venv\Scripts\activate  # Windows

# 3. Installer les dépendances
pip install -r requirements.txt
npm install

# 4. Démarrer l'application (2 terminaux)
python app_fixed.py      # Terminal 1 - Backend (port 5000)
npm run dev             # Terminal 2 - Frontend (port 3000)
```

### **🌐 Accès à l'application**
- **Frontend React** : http://localhost:3000
- **API Backend** : http://localhost:5000

> 📖 **Guide complet** : Consultez [GUIDE_INSTALLATION.md](GUIDE_INSTALLATION.md) pour des instructions détaillées

## Utilisation

### 1. Interface Graphique (Recommandé)
```bash
python lancer_interface.py
```

L'interface graphique offre:
- Chargement et entraînement du modèle
- Saisie interactive des symptômes
- Affichage des maladies probables
- Recommandations d'analyses
- Confirmation de diagnostic
- Génération de rapports

### 2. Démonstration
```bash
python lancer_demo.py
```

La démonstration inclut:
- Cas cliniques prédéfinis
- Mode interactif en ligne de commande
- Tests de toutes les fonctionnalités

### 3. Utilisation Programmatique
```python
from diagnostic_medical_system import DiagnosticMedicalSystem

# Initialisation
system = DiagnosticMedicalSystem()

# Chargement des données
system.load_data(
    '100_maladies_symptomes_complets (1).csv',
    '100_maladies_analyses_resultats.csv'
)

# Entraînement du modèle
accuracy = system.train_symptom_model()

# Prédiction
symptoms = ["fièvre", "céphalées", "fatigue"]
diseases = system.predict_diseases_from_symptoms(symptoms)

# Analyses recommandées
analyses = system.get_recommended_analyses(diseases[0]['maladie'])

# Confirmation de diagnostic
results = {"NFS": "leucocytose", "CRP": "élevée"}
confirmation = system.confirm_diagnosis_with_results(
    diseases[0]['maladie'], 
    results
)
```

## Données

### Fichier des Symptômes
`100_maladies_symptomes_complets (1).csv`
- 106 maladies répertoriées
- 9 symptômes principaux par maladie
- Descriptions détaillées des symptômes

### Fichier des Analyses
`100_maladies_analyses_resultats.csv`
- Analyses biologiques recommandées par maladie
- Résultats attendus pour chaque analyse
- Examens complémentaires suggérés

## Algorithmes Utilisés

### 1. Vectorisation TF-IDF
- Transformation des symptômes en vecteurs numériques
- Pondération par fréquence et rareté des termes
- Gestion de la variabilité linguistique

### 2. Random Forest Classifier
- Ensemble de 100 arbres de décision
- Gestion du déséquilibre des classes
- Robustesse aux données bruitées

### 3. Système de Scoring
- Probabilités de prédiction
- Scores de confiance pour la confirmation
- Seuils adaptatifs

## Exemples d'Utilisation

### Cas Clinique 1: Paludisme
```
Symptômes: fièvre cyclique, frissons, sueurs, céphalées
Prédiction: Paludisme (85.2%)
Analyses: Frottis sanguin, TDR paludisme, NFS
Confirmation: Frottis positif → Diagnostic confirmé (92%)
```

### Cas Clinique 2: Pneumonie
```
Symptômes: fièvre, toux productive, dyspnée, douleurs thoraciques
Prédiction: Pneumonie bactérienne (78.9%)
Analyses: NFS, CRP, Radio thorax, ECBC
Confirmation: CRP élevée, Radio positive → Diagnostic confirmé (87%)
```

## Limitations et Avertissements

### Limitations Techniques
- Basé sur une base de données de 106 maladies
- Précision dépendante de la qualité des données d'entrée
- Nécessite une validation médicale professionnelle

### Avertissements Médicaux
⚠️ **IMPORTANT**: Ce système est un outil d'aide au diagnostic uniquement.
- Il ne remplace pas l'expertise médicale professionnelle
- Les résultats doivent être validés par un médecin qualifié
- Ne pas utiliser pour des décisions médicales critiques sans supervision

## Performance du Modèle

### Métriques d'Évaluation
- Précision globale: ~75-85% (selon les données)
- Sensibilité: Variable selon les maladies
- Spécificité: Optimisée pour réduire les faux positifs

### Validation
- Division train/test (80/20)
- Validation croisée stratifiée
- Évaluation sur cas cliniques réels

## Développement et Contribution

### Architecture du Code
```
DiagnosticMedicalSystem
├── load_data()                    # Chargement des données
├── train_symptom_model()          # Entraînement ML
├── predict_diseases_from_symptoms() # Prédiction
├── get_recommended_analyses()     # Analyses recommandées
├── confirm_diagnosis_with_results() # Confirmation
└── generate_diagnostic_report()   # Génération de rapports
```

### Extensions Possibles
- Intégration de nouvelles maladies
- Amélioration des algorithmes ML
- Interface web
- API REST
- Base de données relationnelle

## Dépendances

```
pandas>=1.3.0          # Manipulation de données
numpy>=1.21.0          # Calculs numériques
scikit-learn>=1.0.0    # Machine Learning
matplotlib>=3.4.0      # Visualisation
seaborn>=0.11.0        # Graphiques statistiques
joblib>=1.1.0          # Sérialisation de modèles
tkinter                # Interface graphique
```

## Support et Contact

### Problèmes Courants
1. **Erreur de chargement des données**: Vérifiez la présence des fichiers CSV
2. **Erreur d'importation**: Installez les dépendances avec `pip install -r requirements.txt`
3. **Performance lente**: Réduisez le nombre d'estimateurs dans RandomForest

### Logs et Débogage
- Les erreurs sont affichées dans la console
- Utilisez le mode verbose pour plus de détails
- Vérifiez les formats des fichiers CSV

## Licence et Utilisation

Ce système est développé à des fins éducatives et de recherche.
- Utilisation libre pour la recherche médicale
- Validation requise avant utilisation clinique
- Respect des réglementations médicales locales

## Historique des Versions

### Version 1.0
- Système de base avec 106 maladies
- Interface graphique complète
- Algorithmes ML optimisés
- Documentation complète

---

**Développé pour l'assistance au diagnostic médical**  
**⚠️ Outil d'aide uniquement - Validation médicale requise**