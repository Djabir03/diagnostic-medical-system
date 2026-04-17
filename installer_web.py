#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script d'installation pour l'interface web
"""

import subprocess
import sys
import os

def install_flask():
    """
    Installe Flask et ses dépendances
    """
    print("Installation de Flask...")
    
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "flask>=2.0.0"])
        print("✓ Flask installé avec succès!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Erreur lors de l'installation de Flask: {e}")
        return False

def check_files():
    """
    Vérifie la présence des fichiers nécessaires
    """
    print("Vérification des fichiers...")
    
    required_files = [
        'app.py',
        'templates/base.html',
        'templates/index.html',
        'templates/diagnostic.html',
        'templates/demo.html',
        'templates/about.html',
        'static/style.css',
        'static/script.js',
        'diagnostic_medical_system.py',
        '100_maladies_symptomes_complets (1).csv',
        '100_maladies_analyses_resultats.csv'
    ]
    
    missing_files = []
    for file in required_files:
        if not os.path.exists(file):
            missing_files.append(file)
    
    if missing_files:
        print("✗ Fichiers manquants:")
        for file in missing_files:
            print(f"  - {file}")
        return False
    else:
        print("✓ Tous les fichiers nécessaires sont présents!")
        return True

def test_import():
    """
    Test d'importation de l'application
    """
    print("Test d'importation...")
    
    try:
        from app import app
        print("✓ Application importée avec succès!")
        return True
    except ImportError as e:
        print(f"✗ Erreur d'importation: {e}")
        return False

def main():
    """
    Installation complète de l'interface web
    """
    print("=" * 60)
    print("INSTALLATION DE L'INTERFACE WEB")
    print("=" * 60)
    
    success = True
    
    # 1. Installation de Flask
    if not install_flask():
        success = False
    
    # 2. Vérification des fichiers
    if not check_files():
        success = False
    
    # 3. Test d'importation
    if success and not test_import():
        success = False
    
    # Résumé
    print("\n" + "=" * 60)
    if success:
        print("✓ INSTALLATION RÉUSSIE!")
        print("=" * 60)
        print("\nPour lancer l'interface web:")
        print("  python lancer_web.py")
        print("\nL'application sera accessible sur:")
        print("  http://localhost:5000")
        print("\nPages disponibles:")
        print("  • Accueil: http://localhost:5000/")
        print("  • Diagnostic: http://localhost:5000/diagnostic")
        print("  • Démonstration: http://localhost:5000/demo")
        print("  • À propos: http://localhost:5000/about")
        
    else:
        print("✗ INSTALLATION ÉCHOUÉE!")
        print("=" * 60)
        print("Veuillez corriger les erreurs ci-dessus et relancer l'installation.")
    
    print("\n" + "=" * 60)

if __name__ == "__main__":
    main()