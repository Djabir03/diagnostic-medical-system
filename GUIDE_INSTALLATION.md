# 📋 Guide d'Installation Complet
## Système de Diagnostic Médical - React + Python

Ce guide vous permettra d'installer et de faire fonctionner le projet sur n'importe quel ordinateur.

---

## 🖥️ **Prérequis Système**

### **Système d'exploitation supporté**
- ✅ Windows 10/11
- ✅ macOS 10.15+
- ✅ Linux (Ubuntu 18.04+, Debian, CentOS, etc.)

### **Espace disque requis**
- **Minimum** : 2 GB d'espace libre
- **Recommandé** : 5 GB d'espace libre

---

## 🐍 **1. Installation de Python**

### **Version requise : Python 3.7 ou supérieur**

#### **Windows**
1. Téléchargez Python depuis [python.org](https://www.python.org/downloads/)
2. ⚠️ **IMPORTANT** : Cochez "Add Python to PATH" lors de l'installation
3. Vérifiez l'installation :
```bash
python --version
pip --version
```

#### **macOS**
```bash
# Avec Homebrew (recommandé)
brew install python

# Ou téléchargez depuis python.org
```

#### **Linux (Ubuntu/Debian)**
```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv
```

#### **Linux (CentOS/RHEL)**
```bash
sudo yum install python3 python3-pip
```

---

## 🟢 **2. Installation de Node.js**

### **Version requise : Node.js 16.0 ou supérieur**

#### **Windows & macOS**
1. Téléchargez Node.js depuis [nodejs.org](https://nodejs.org/)
2. Installez la version LTS (recommandée)
3. Vérifiez l'installation :
```bash
node --version
npm --version
```

#### **Linux (Ubuntu/Debian)**
```bash
# Méthode 1 : Via NodeSource
curl -fsSL https://deb.nodesource.com/setup_lts.x | sudo -E bash -
sudo apt-get install -y nodejs

# Méthode 2 : Via snap
sudo snap install node --classic
```

#### **Linux (CentOS/RHEL)**
```bash
sudo yum install nodejs npm
```

---

## 📁 **3. Téléchargement du Projet**

### **Option A : Avec Git (recommandé)**
```bash
# Installez Git si nécessaire
# Windows : https://git-scm.com/download/win
# macOS : brew install git
# Linux : sudo apt install git

# Clonez le projet
git clone [URL_DU_REPOSITORY]
cd diagnostic-medical-system
```

### **Option B : Téléchargement ZIP**
1. Téléchargez le fichier ZIP du projet
2. Extrayez-le dans un dossier de votre choix
3. Ouvrez un terminal dans ce dossier

---

## 🔧 **4. Installation des Dépendances**

### **4.1 Dépendances Python (Backend)**

#### **Création d'un environnement virtuel (recommandé)**
```bash
# Création de l'environnement virtuel
python -m venv venv

# Activation
# Windows :
venv\Scripts\activate
# macOS/Linux :
source venv/bin/activate
```

#### **Installation des packages Python**
```bash
# Installation depuis requirements.txt
pip install -r requirements.txt

# Ou installation manuelle :
pip install pandas>=1.3.0
pip install numpy>=1.21.0
pip install scikit-learn>=1.0.0
pip install matplotlib>=3.4.0
pip install seaborn>=0.11.0
pip install joblib>=1.1.0
pip install flask>=3.0.0
pip install werkzeug>=3.0.0
```

### **4.2 Dépendances Node.js (Frontend)**

```bash
# Installation des dépendances React
npm install

# Ou avec Yarn si vous préférez :
# yarn install
```

---

## 📊 **5. Fichiers de Données Requis**

Assurez-vous que ces fichiers sont présents dans le répertoire racine :

✅ **Fichiers obligatoires** :
- `100_maladies_symptomes_complets (1).csv`
- `100_maladies_analyses_resultats.csv`

Si ces fichiers sont manquants, le système ne pourra pas fonctionner.

---

## 🚀 **6. Démarrage de l'Application**

### **6.1 Démarrage du Backend Python**

```bash
# Dans un premier terminal
# Activez l'environnement virtuel si nécessaire
source venv/bin/activate  # macOS/Linux
# ou
venv\Scripts\activate     # Windows

# Démarrez le serveur Flask
python app_fixed.py
```

**Le backend sera accessible sur** : `http://localhost:5000`

### **6.2 Démarrage du Frontend React**

```bash
# Dans un second terminal
# Démarrez le serveur de développement React
npm run dev
```

**Le frontend sera accessible sur** : `http://localhost:3000`

---

## 🌐 **7. Accès à l'Application**

1. **Ouvrez votre navigateur**
2. **Allez sur** : `http://localhost:3000`
3. **L'application devrait se charger avec** :
   - Page d'accueil
   - Interface de diagnostic
   - Démonstration
   - Page À propos

---

## ✅ **8. Vérification de l'Installation**

### **8.1 Test du Backend**
```bash
# Test de l'API
curl http://localhost:5000/api/model_status
```

### **8.2 Test du Frontend**
- Ouvrez `http://localhost:3000`
- Naviguez vers "Diagnostic"
- Cliquez sur "Charger le Modèle"
- Testez la saisie de symptômes

---

## 🛠️ **9. Résolution des Problèmes Courants**

### **Problème : "Python n'est pas reconnu"**
**Solution** : Ajoutez Python au PATH système
- Windows : Réinstallez Python en cochant "Add to PATH"
- macOS/Linux : Ajoutez `export PATH="/usr/local/bin/python3:$PATH"` à votre `.bashrc`

### **Problème : "npm n'est pas reconnu"**
**Solution** : Réinstallez Node.js depuis le site officiel

### **Problème : "Module not found"**
**Solution** : Réinstallez les dépendances
```bash
# Python
pip install -r requirements.txt

# Node.js
rm -rf node_modules
npm install
```

### **Problème : "Port déjà utilisé"**
**Solution** : Changez les ports dans la configuration
- Backend : Modifiez le port dans `app_fixed.py`
- Frontend : Modifiez le port dans `vite.config.js`

### **Problème : "Fichiers CSV manquants"**
**Solution** : Vérifiez la présence des fichiers de données
```bash
ls -la *.csv
```

### **Problème : "CORS Error"**
**Solution** : Vérifiez que le proxy est configuré dans `vite.config.js`

---

## 📦 **10. Déploiement en Production**

### **10.1 Build du Frontend**
```bash
npm run build
```

### **10.2 Serveur de Production**
```bash
# Utilisez un serveur WSGI comme Gunicorn
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app_fixed:app
```

---

## 🔒 **11. Sécurité et Bonnes Pratiques**

### **Variables d'environnement**
Créez un fichier `.env` pour les configurations sensibles :
```env
FLASK_SECRET_KEY=your_secret_key_here
FLASK_ENV=production
```

### **Firewall**
- Ouvrez les ports 3000 et 5000 si nécessaire
- En production, utilisez un reverse proxy (nginx)

---

## 📋 **12. Liste de Vérification Finale**

Avant de considérer l'installation comme réussie, vérifiez :

- [ ] Python 3.7+ installé et dans le PATH
- [ ] Node.js 16+ installé et dans le PATH
- [ ] Environnement virtuel Python créé et activé
- [ ] Dépendances Python installées (`pip list`)
- [ ] Dépendances Node.js installées (`npm list`)
- [ ] Fichiers CSV présents dans le répertoire
- [ ] Backend démarre sans erreur sur le port 5000
- [ ] Frontend démarre sans erreur sur le port 3000
- [ ] Application accessible dans le navigateur
- [ ] Chargement du modèle ML fonctionne
- [ ] Interface de diagnostic répond correctement

---

## 📞 **13. Support et Aide**

### **Logs utiles pour le débogage**
```bash
# Logs Python
python app_fixed.py --verbose

# Logs Node.js
npm run dev --verbose
```

### **Informations système utiles**
```bash
# Versions installées
python --version
node --version
npm --version
pip --version

# Packages installés
pip list
npm list --depth=0
```

---

## 🎯 **Résumé des Commandes Essentielles**

```bash
# 1. Installation des dépendances
pip install -r requirements.txt
npm install

# 2. Démarrage (2 terminaux)
# Terminal 1 - Backend
python app_fixed.py

# Terminal 2 - Frontend  
npm run dev

# 3. Accès
# http://localhost:3000
```

---

**🎉 Félicitations ! Votre système de diagnostic médical est maintenant opérationnel !**

> ⚠️ **Rappel Important** : Ce système est un outil d'aide au diagnostic uniquement. Il ne remplace pas l'expertise médicale professionnelle.