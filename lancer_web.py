#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de lancement pour l'interface web du système de diagnostic médical
"""

import sys
import os
import webbrowser
import time
import threading

# Ajouter le répertoire courant au path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def open_browser():
    """
    Ouvre le navigateur après un délai
    """
    time.sleep(2)  # Attendre que le serveur démarre
    webbrowser.open('http://localhost:5000')

def main():
    """
    Lance l'application web
    """
    print("🌐 SYSTÈME DE DIAGNOSTIC MÉDICAL - INTERFACE WEB")
    print("=" * 60)
    print("Démarrage de l'application web...")
    print()
    print("📋 Fonctionnalités disponibles:")
    print("  • Analyse des symptômes avec IA")
    print("  • Recommandations d'analyses médicales")
    print("  • Confirmation de diagnostic")
    print("  • Génération de rapports complets")
    print("  • Cas cliniques de démonstration")
    print()
    print("🔗 L'application sera accessible sur:")
    print("   http://localhost:5000")
    print()
    print("⚠️  AVERTISSEMENT:")
    print("   Outil d'aide au diagnostic uniquement")
    print("   Validation médicale professionnelle requise")
    print()
    print("=" * 60)
    
    # Ouvrir le navigateur automatiquement
    browser_thread = threading.Thread(target=open_browser)
    browser_thread.daemon = True
    browser_thread.start()
    
    try:
        # Importer et lancer l'application Flask
        from app import app
        app.run(debug=False, host='0.0.0.0', port=5000)
    except ImportError as e:
        print(f"❌ Erreur d'importation: {e}")
        print("Assurez-vous que Flask est installé: pip install flask")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Erreur lors du démarrage: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()