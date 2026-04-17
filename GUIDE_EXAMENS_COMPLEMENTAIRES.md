# 🔬 GUIDE DES EXAMENS COMPLÉMENTAIRES

## ✨ Nouvelle Fonctionnalité Ajoutée

Le système de diagnostic médical dispose maintenant d'une **fonctionnalité avancée de suggestion d'examens complémentaires** qui aide les médecins à identifier les examens les plus pertinents selon les symptômes et maladies probables.

## 🎯 Objectifs

- **Aide à la décision médicale** : Suggérer des examens pertinents
- **Approche systématique** : Couvrir tous les aspects du diagnostic
- **Priorisation intelligente** : Classer les examens par urgence
- **Optimisation des coûts** : Éviter les examens redondants

## 🚀 Comment Utiliser

### Étape 1: Analyse des Symptômes
1. Saisissez les symptômes du patient
2. Lancez l'analyse (standard ou rapide)
3. Consultez les maladies probables

### Étape 2: Suggestions d'Examens
1. Cliquez sur **"Suggérer des Examens"**
2. Le système analyse automatiquement :
   - Les symptômes saisis
   - Les maladies probables
   - Les corrélations médicales

### Étape 3: Consultation des Résultats
Deux vues sont disponibles :

#### 📋 Vue par Catégorie
- **Examens biologiques de base** : NFS, CRP, VS, etc.
- **Examens cardiovasculaires** : ECG, Échocardiographie, etc.
- **Examens neurologiques** : Scanner, IRM, EEG, etc.
- **Examens digestifs** : Échographie, Endoscopie, etc.
- **Examens respiratoires** : Radio thorax, Scanner, etc.
- **Examens infectieux** : Hémocultures, Sérologies, etc.
- **Examens endocriniens** : TSH, Glycémie, etc.
- **Examens spécialisés** : Selon la pathologie

#### ⚡ Vue par Priorité
- **🚨 Urgent (< 24h)** : Examens vitaux
- **⚠️ Important (< 48h)** : Examens diagnostiques
- **🕐 Complémentaire (< 1 semaine)** : Examens de suivi

## 🔍 Fonctionnalités Avancées

### Détails des Examens
- Cliquez sur l'icône ℹ️ pour voir :
  - **Description complète** de l'examen
  - **Indications médicales**
  - **Préparation nécessaire**
  - **Durée approximative**
  - **Coût estimé**

### Intelligence Contextuelle
Le système adapte ses suggestions selon :
- **Symptômes spécifiques** : Douleur thoracique → ECG prioritaire
- **Maladies probables** : Diabète suspecté → HbA1c suggérée
- **Combinaisons symptomatiques** : Fièvre + céphalées → Examens infectieux

## 📊 Exemples d'Utilisation

### Cas 1: Douleur Thoracique
**Symptômes** : Douleur thoracique, dyspnée, palpitations

**Examens suggérés** :
- **Urgent** : ECG, Troponines, Radio thorax
- **Important** : Échocardiographie, D-dimères
- **Complémentaire** : Test d'effort, Holter

### Cas 2: Syndrome Infectieux
**Symptômes** : Fièvre, frissons, céphalées, nausées

**Examens suggérés** :
- **Urgent** : NFS, CRP, Hémocultures
- **Important** : ECBU, Procalcitonine
- **Complémentaire** : Sérologies, Frottis sanguin

### Cas 3: Troubles Digestifs
**Symptômes** : Douleurs abdominales, nausées, vomissements

**Examens suggérés** :
- **Important** : Échographie abdominale, Bilan hépatique
- **Complémentaire** : Fibroscopie, Scanner abdominal

## 🎨 Interface Utilisateur

### Codes Couleur
- 🔵 **Bleu** : Examens biologiques de base
- 🔴 **Rouge** : Examens cardiovasculaires
- 🟡 **Jaune** : Examens digestifs
- 🟢 **Vert** : Examens respiratoires
- ⚫ **Gris** : Examens infectieux
- 🟣 **Violet** : Examens spécialisés

### Icônes
- 🧪 **Fiole** : Analyses biologiques
- ❤️ **Cœur** : Examens cardiaques
- 🧠 **Cerveau** : Examens neurologiques
- 🫁 **Poumons** : Examens respiratoires
- 🦠 **Virus** : Examens infectieux

## ⚙️ Configuration Technique

### API Endpoints
- `POST /api/complementary_exams` : Suggestions d'examens
- `GET /api/examination_details/<exam>` : Détails d'un examen

### Paramètres
```json
{
  "symptoms": ["symptôme1", "symptôme2"],
  "diseases": [{"maladie": "nom", "pourcentage": "85%"}],
  "exclude_basic": false
}
```

### Réponse
```json
{
  "examinations_by_category": {
    "Examens biologiques": ["NFS", "CRP"],
    "Examens cardiovasculaires": ["ECG"]
  },
  "examinations_by_priority": {
    "Urgent (< 24h)": ["ECG", "Troponines"],
    "Important (< 48h)": ["NFS", "CRP"]
  }
}
```

## 🔒 Avertissements Médicaux

⚠️ **IMPORTANT** :
- Cette fonctionnalité est un **OUTIL D'AIDE** uniquement
- Elle ne remplace **JAMAIS** le jugement médical
- Les suggestions doivent être **validées par un professionnel**
- Toujours considérer le **contexte clinique complet**
- En cas d'urgence, suivre les **protocoles établis**

## 🚀 Avantages

✅ **Exhaustivité** : Couvre tous les systèmes organiques
✅ **Priorisation** : Classe par urgence médicale
✅ **Contextualisation** : Adapté aux symptômes spécifiques
✅ **Éducation** : Détails pédagogiques sur chaque examen
✅ **Efficacité** : Interface intuitive et rapide
✅ **Évolutivité** : Base de données extensible

## 📈 Statistiques d'Utilisation

Le système peut suggérer :
- **50+ examens différents** répartis en 8 catégories
- **3 niveaux de priorité** pour optimiser la prise en charge
- **Détails complets** pour chaque examen
- **Adaptation intelligente** selon le contexte clinique

---

**🎉 Cette fonctionnalité transforme le système en un véritable assistant diagnostique complet !**