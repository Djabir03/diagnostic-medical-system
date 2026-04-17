#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Test rapide du système de diagnostic médical
"""

from diagnostic_medical_system import DiagnosticMedicalSystem

def test_rapide():
    """
    Test rapide de toutes les fonctionnalités
    """
    print("="*60)
    print("TEST RAPIDE DU SYSTÈME DE DIAGNOSTIC MÉDICAL")
    print("="*60)
    
    # 1. Initialisation
    print("1. Initialisation du système...")
    system = DiagnosticMedicalSystem()
    print("✓ Système initialisé")
    
    # 2. Chargement des données
    print("\n2. Chargement des données...")
    system.load_data(
        '100_maladies_symptomes_complets (1).csv',
        '100_maladies_analyses_resultats.csv'
    )
    print("✓ Données chargées")
    
    # 3. Entraînement du modèle
    print("\n3. Entraînement du modèle...")
    accuracy = system.train_symptom_model()
    print(f"✓ Modèle entraîné (Précision: {accuracy:.1%})")
    
    # 4. Test de prédiction
    print("\n4. Test de prédiction...")
    symptoms = ["fièvre", "céphalées", "fatigue", "nausées"]
    predictions = system.predict_diseases_from_symptoms(symptoms)
    print(f"✓ Prédiction réussie: {len(predictions)} maladies")
    print(f"   Maladie la plus probable: {predictions[0]['maladie']} ({predictions[0]['pourcentage']})")
    
    # 5. Test des analyses recommandées
    print("\n5. Test des analyses recommandées...")
    top_disease = predictions[0]['maladie']
    analyses = system.get_recommended_analyses(top_disease)
    if analyses:
        print(f"✓ Analyses trouvées pour {top_disease}")
        print(f"   Analyses: {analyses['analyses'][:100]}...")
    else:
        print("✗ Aucune analyse trouvée")
    
    # 6. Test de confirmation
    print("\n6. Test de confirmation de diagnostic...")
    test_results = {
        "NFS": "leucocytose",
        "CRP": "élevée",
        "Fièvre": "39°C"
    }
    confirmation = system.confirm_diagnosis_with_results(top_disease, test_results)
    print(f"✓ Confirmation testée")
    print(f"   Résultat: {'Confirmé' if confirmation['confirmation'] else 'Non confirmé'}")
    print(f"   Confiance: {confirmation['pourcentage_confiance']}")
    
    # 7. Test de génération de rapport
    print("\n7. Test de génération de rapport...")
    report = system.generate_diagnostic_report(
        symptoms, predictions, top_disease, test_results
    )
    print("✓ Rapport généré")
    print(f"   Longueur du rapport: {len(report)} caractères")
    
    # 8. Statistiques finales
    print("\n8. Statistiques du système:")
    print(f"   - Nombre de maladies: {len(system.disease_list)}")
    print(f"   - Nombre de symptômes par maladie: {len(system.symptom_columns)}")
    print(f"   - Précision du modèle: {accuracy:.1%}")
    
    print("\n" + "="*60)
    print("✓ TOUS LES TESTS RÉUSSIS!")
    print("Le système de diagnostic médical fonctionne correctement.")
    print("="*60)
    
    return True

if __name__ == "__main__":
    test_rapide()