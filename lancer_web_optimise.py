#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de lancement pour l'application web optimisée
Compatible avec Python 3.14
"""

import subprocess
import sys
import os
import webbrowser
import time

def main():
    """
    Lance l'application web optimisée
    """
    print("🚀 LANCEMENT DU SYSTÈME DE DIAGNOSTIC MÉDICAL OPTIMISÉ")
    print("=" * 60)
    print("✅ Toutes les optimisations de performance sont activées:")
    print("   • Cache de prédiction intelligent")
    print("   • Mode ultra-rapide (similarité cosinus)")
    print("   • Algorithme optimisé (50 arbres, parallélisation)")
    print("   • Pré-calcul des matrices de caractéristiques")
    print("   • Autocomplétion intelligente")
    print("   • Interface web moderne et responsive")
    print()
    
    # Vérifier que les fichiers nécessaires existent
    required_files = [
        'app_simple.py',
        'diagnostic_medical_system.py',
        '100_maladies_symptomes_complets (1).csv',
        '100_maladies_analyses_resultats.csv',
        'templates/index.html',
        'templates/diagnostic.html',
        'static/style.css'
    ]
    
    missing_files = []
    for file in required_files:
        if not os.path.exists(file):
            missing_files.append(file)
    
    if missing_files:
        print("❌ ERREUR: Fichiers manquants:")
        for file in missing_files:
            print(f"   • {file}")
        print("\nVeuillez vous assurer que tous les fichiers sont présents.")
        return
    
    print("✅ Tous les fichiers requis sont présents")
    print()
    
    # Lancer le serveur
    print("🌐 Démarrage du serveur web...")
    
    try:
        # Démarrer le serveur en arrière-plan
        process = subprocess.Popen([sys.executable, 'app_simple.py'])
        
        # Attendre que le serveur démarre
        print("⏳ Attente du démarrage du serveur...")
        time.sleep(3)
        
        # Ouvrir le navigateur
        url = "http://localhost:8080"
        print(f"🌍 Ouverture du navigateur sur {url}")
        webbrowser.open(url)
        
        print()
        print("=" * 60)
        print("🎉 APPLICATION LANCÉE AVEC SUCCÈS!")
        print("=" * 60)
        print(f"📱 Interface web: {url}")
        print("🔧 Mode: Production optimisé")
        print("⚡ Performances: Maximales")
        print()
        print("📋 FONCTIONNALITÉS DISPONIBLES:")
        print("   • Diagnostic intelligent avec IA")
        print("   • Autocomplétion des symptômes et analyses")
        print("   • Mode rapide et ultra-rapide")
        print("   • Statistiques de performance en temps réel")
        print("   • Génération de rapports médicaux")
        print("   • Interface responsive (mobile/desktop)")
        print()
        print("⚠️  IMPORTANT:")
        print("   Ce système est un OUTIL D'AIDE au diagnostic uniquement.")
        print("   Une validation par un professionnel de santé est OBLIGATOIRE.")
        print()
        print("🛑 Pour arrêter l'application: Appuyez sur Ctrl+C")
        print("=" * 60)
        
        # Attendre l'arrêt
        try:
            process.wait()
        except KeyboardInterrupt:
            print("\n🛑 Arrêt de l'application...")
            process.terminate()
            process.wait()
            print("✅ Application arrêtée proprement")
            
    except Exception as e:
        print(f"❌ ERREUR lors du lancement: {e}")
        print("\n🔧 SOLUTIONS POSSIBLES:")
        print("   1. Vérifiez que Python est correctement installé")
        print("   2. Vérifiez que le port 8080 est libre")
        print("   3. Exécutez: python app_simple.py")
        print("   4. Consultez la documentation dans README.md")

if __name__ == "__main__":
    main()