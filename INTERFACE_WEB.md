# 🌐 Interface Web - Système de Diagnostic Médical

## 🎯 Vue d'Ensemble

L'interface web moderne permet d'accéder au système de diagnostic médical directement depuis votre navigateur. Elle offre une expérience utilisateur intuitive et responsive avec toutes les fonctionnalités du système.

## 🚀 Démarrage Rapide

### 1. Installation
```bash
# Installer les dépendances web
python installer_web.py

# Ou manuellement
pip install flask>=2.0.0
```

### 2. Lancement
```bash
# Lancer l'interface web
python lancer_web.py
```

### 3. Accès
Ouvrez votre navigateur et accédez à : **http://localhost:5000**

## 📱 Pages Disponibles

### 🏠 **Accueil** (`/`)
- Vue d'ensemble du système
- Statistiques de performance
- Guide d'utilisation
- Fonctionnalités principales

### 🩺 **Diagnostic** (`/diagnostic`)
- **Interface principale de diagnostic**
- Chargement automatique du modèle ML
- Saisie interactive des symptômes
- Prédiction des maladies avec scores
- Recommandations d'analyses médicales
- Confirmation de diagnostic
- Génération de rapports complets

### 🎮 **Démonstration** (`/demo`)
- Cas cliniques prédéfinis
- Analyse automatique des symptômes
- Résultats en temps réel
- Exemples : Paludisme, Pneumonie, Diabète

### ℹ️ **À propos** (`/about`)
- Spécifications techniques
- Performance du modèle
- Architecture du système
- Limitations et avertissements

## 🔧 Fonctionnalités Techniques

### 🤖 **Backend Flask**
- API RESTful complète
- Gestion des sessions utilisateur
- Chargement asynchrone du modèle ML
- Gestion d'erreurs robuste

### 🎨 **Frontend Moderne**
- **Bootstrap 5** - Interface responsive
- **jQuery** - Interactions dynamiques
- **Font Awesome** - Icônes professionnelles
- **CSS personnalisé** - Design médical

### 📊 **Fonctionnalités Avancées**
- Chargement progressif du modèle
- Notifications en temps réel
- Validation des formulaires
- Export et impression des rapports
- Interface mobile-friendly

## 🛠️ Architecture de l'API

### 📡 **Endpoints Principaux**

#### **Gestion du Modèle**
```
POST /api/load_model          # Démarrer le chargement du modèle
GET  /api/model_status        # Vérifier l'état du modèle
```

#### **Diagnostic**
```
POST /api/predict             # Prédire les maladies
GET  /api/analyses/<maladie>  # Analyses recommandées
POST /api/confirm             # Confirmer le diagnostic
POST /api/report              # Générer un rapport
```

#### **Utilitaires**
```
GET  /api/diseases            # Liste des maladies
GET  /api/demo_cases          # Cas de démonstration
```

### 📝 **Format des Données**

#### **Prédiction de Maladies**
```json
{
  "symptoms": ["fièvre", "céphalées", "fatigue"]
}
```

**Réponse :**
```json
{
  "predictions": [
    {
      "maladie": "Paludisme (Malaria)",
      "probabilite": 0.063,
      "pourcentage": "6.3%"
    }
  ]
}
```

#### **Confirmation de Diagnostic**
```json
{
  "disease_name": "Paludisme (Malaria)",
  "analysis_results": {
    "Frottis sanguin": "Plasmodium positif",
    "NFS": "thrombocytopénie"
  }
}
```

## 🎯 Guide d'Utilisation

### 📋 **Processus de Diagnostic Complet**

#### **Étape 1 : Chargement du Modèle**
1. Accéder à la page Diagnostic
2. Le modèle se charge automatiquement
3. Barre de progression en temps réel
4. Notification de fin de chargement

#### **Étape 2 : Saisie des Symptômes**
1. Entrer les symptômes (un par ligne)
2. Cliquer sur "Analyser les Symptômes"
3. Attendre l'analyse par IA

#### **Étape 3 : Sélection de Maladie**
1. Consulter les maladies probables
2. Sélectionner la maladie à investiguer
3. Voir les analyses recommandées

#### **Étape 4 : Saisie des Résultats**
1. Entrer les résultats d'analyses
2. Format : `nom_analyse=résultat`
3. Confirmer le diagnostic

#### **Étape 5 : Rapport Final**
1. Générer le rapport complet
2. Imprimer ou sauvegarder
3. Historique de la consultation

### 🎮 **Mode Démonstration**

#### **Cas Cliniques Prêts**
- **Paludisme** : Fièvre cyclique, frissons, sueurs
- **Pneumonie** : Toux productive, dyspnée, fièvre
- **Diabète** : Polyurie, polydipsie, amaigrissement

#### **Utilisation**
1. Sélectionner un cas clinique
2. Cliquer sur "Analyser ce Cas"
3. Voir les résultats automatiques
4. Analyses recommandées incluses

## 🔒 Sécurité et Performance

### 🛡️ **Mesures de Sécurité**
- Validation côté serveur
- Gestion des sessions Flask
- Protection contre les injections
- Limitation des requêtes

### ⚡ **Optimisations**
- Chargement asynchrone du modèle
- Cache des prédictions en session
- Compression des réponses
- Interface responsive

## 🎨 Personnalisation

### 🖌️ **Styles CSS**
Fichier : `static/style.css`
- Variables CSS personnalisables
- Thème médical professionnel
- Animations et transitions
- Mode impression optimisé

### 📱 **Responsive Design**
- Mobile-first approach
- Breakpoints Bootstrap
- Navigation adaptative
- Tableaux scrollables

## 🐛 Dépannage

### ❌ **Problèmes Courants**

#### **Erreur de Chargement du Modèle**
```
Solution : Vérifier les fichiers CSV
- 100_maladies_symptomes_complets (1).csv
- 100_maladies_analyses_resultats.csv
```

#### **Erreur Flask**
```bash
# Réinstaller Flask
pip install --upgrade flask
```

#### **Port 5000 Occupé**
```python
# Modifier dans app.py
app.run(port=5001)  # Changer le port
```

### 🔍 **Logs et Debug**
```bash
# Mode debug (développement uniquement)
export FLASK_DEBUG=1
python lancer_web.py
```

## 📊 Monitoring

### 📈 **Métriques Disponibles**
- Temps de chargement du modèle
- Nombre de prédictions
- Taux de confirmation des diagnostics
- Erreurs et exceptions

### 📝 **Logs**
- Requêtes HTTP
- Erreurs d'API
- Performance du modèle
- Actions utilisateur

## 🚀 Déploiement

### 🌐 **Production**
Pour un déploiement en production, utilisez un serveur WSGI :

```bash
# Avec Gunicorn
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app

# Avec uWSGI
pip install uwsgi
uwsgi --http :5000 --wsgi-file app.py --callable app
```

### 🐳 **Docker** (Optionnel)
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 5000
CMD ["python", "lancer_web.py"]
```

## 📋 Checklist de Vérification

### ✅ **Avant Utilisation**
- [ ] Flask installé (`pip install flask`)
- [ ] Fichiers CSV présents
- [ ] Port 5000 disponible
- [ ] Navigateur moderne (Chrome, Firefox, Safari, Edge)

### ✅ **Test Fonctionnel**
- [ ] Page d'accueil accessible
- [ ] Modèle se charge correctement
- [ ] Prédictions fonctionnent
- [ ] Analyses recommandées s'affichent
- [ ] Rapports se génèrent
- [ ] Démonstration opérationnelle

## 🎯 Avantages de l'Interface Web

### 🌟 **Pour les Utilisateurs**
- **Accessibilité** : Aucune installation locale requise
- **Intuitivité** : Interface graphique moderne
- **Mobilité** : Accessible depuis tout appareil
- **Collaboration** : Partage facile des résultats

### 🔧 **Pour les Développeurs**
- **Maintenance** : Mise à jour centralisée
- **Évolutivité** : Ajout facile de fonctionnalités
- **Intégration** : API REST standard
- **Monitoring** : Logs et métriques centralisés

## ⚠️ Avertissements Importants

### 🏥 **Usage Médical**
> **ATTENTION** : Cette interface web est un outil d'aide au diagnostic uniquement.
> - Ne remplace pas l'expertise médicale professionnelle
> - Validation par un médecin qualifié requise
> - Ne pas utiliser pour des décisions critiques sans supervision

### 🔒 **Sécurité**
- Utiliser HTTPS en production
- Configurer un pare-feu approprié
- Sauvegarder régulièrement les données
- Respecter les réglementations RGPD/HIPAA

---

**🌐 Interface Web Développée avec ❤️ pour l'Amélioration des Soins de Santé**  
**⚠️ Outil d'Aide Uniquement - Validation Médicale Professionnelle Requise**