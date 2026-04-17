#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script d'installation et de configuration du système de diagnostic médical
"""

import subprocess
import sys
import os

def install_requirements():
    """
    Installe les dépendances requises
    """
    print("Installation des dépendances...")
    
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✓ Dépendances installées avec succès!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Erreur lors de l'installation des dépendances: {e}")
        return False

def check_data_files():
    """
    Vérifie la présence des fichiers de données
    """
    print("Vérification des fichiers de données...")
    
    required_files = [
        '100_maladies_symptomes_complets (1).csv',
        '100_maladies_analyses_resultats.csv'
    ]
    
    missing_files = []
    for file in required_files:
        if not os.path.exists(file):
            missing_files.append(file)
    
    if missing_files:
        print("✗ Fichiers de données manquants:")
        for file in missing_files:
            print(f"  - {file}")
        return False
    else:
        print("✓ Tous les fichiers de données sont présents!")
        return True

def test_system():
    """
    Test rapide du système
    """
    print("Test du système...")
    
    try:
        from diagnostic_medical_system import DiagnosticMedicalSystem
        
        # Test d'initialisation
        system = DiagnosticMedicalSystem()
        print("✓ Système initialisé avec succès!")
        
        # Test de chargement des données
        system.load_data(
            '100_maladies_symptomes_complets (1).csv',
            '100_maladies_analyses_resultats.csv'
        )
        print("✓ Données chargées avec succès!")
        
        # Test d'entraînement
        accuracy = system.train_symptom_model()
        print(f"✓ Modèle entraîné avec succès! Précision: {accuracy:.1%}")
        
        # Test de prédiction
        test_symptoms = ["fièvre", "céphalées", "fatigue"]
        predictions = system.predict_diseases_from_symptoms(test_symptoms)
        print(f"✓ Test de prédiction réussi! {len(predictions)} maladies prédites.")
        
        return True
        
    except Exception as e:
        print(f"✗ Erreur lors du test: {e}")
        return False

def create_launcher_scripts():
    """
    Crée des scripts de lancement
    """
    print("Création des scripts de lancement...")
    
    # Script pour l'interface graphique
    gui_script = """#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from interface_diagnostic import main

if __name__ == "__main__":
    main()
"""
    
    with open("lancer_interface.py", "w", encoding="utf-8") as f:
        f.write(gui_script)
    
    # Script pour la démonstration
    demo_script = """#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from demo_diagnostic import main

if __name__ == "__main__":
    main()
"""
    
    with open("lancer_demo.py", "w", encoding="utf-8") as f:
        f.write(demo_script)
    
    print("✓ Scripts de lancement créés!")

def main():
    """
    Fonction principale d'installation
    """
    print("="*60)
    print("INSTALLATION DU SYSTÈME DE DIAGNOSTIC MÉDICAL")
    print("="*60)
    
    success = True
    
    # 1. Installation des dépendances
    if not install_requirements():
        success = False
    
    # 2. Vérification des fichiers de données
    if not check_data_files():
        success = False
        print("\nVeuillez vous assurer que les fichiers de données sont présents:")
        print("- 100_maladies_symptomes_complets (1).csv")
        print("- 100_maladies_analyses_resultats.csv")
    
    # 3. Test du système
    if success and not test_system():
        success = False
    
    # 4. Création des scripts de lancement
    if success:
        create_launcher_scripts()
    
    # Résumé
    print("\n" + "="*60)
    if success:
        print("✓ INSTALLATION RÉUSSIE!")
        print("="*60)
        print("\nPour utiliser le système:")
        print("1. Interface graphique: python lancer_interface.py")
        print("2. Démonstration: python lancer_demo.py")
        print("3. Système principal: python diagnostic_medical_system.py")
        
        print("\nFichiers créés:")
        print("- diagnostic_medical_system.py (système principal)")
        print("- interface_diagnostic.py (interface graphique)")
        print("- demo_diagnostic.py (démonstration)")
        print("- lancer_interface.py (lanceur GUI)")
        print("- lancer_demo.py (lanceur démo)")
        
    else:
        print("✗ INSTALLATION ÉCHOUÉE!")
        print("="*60)
        print("Veuillez corriger les erreurs ci-dessus et relancer l'installation.")
    
    print("\n" + "="*60)

if __name__ == "__main__":
    main()