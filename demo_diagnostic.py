#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de démonstration du système de diagnostic médical
"""

from diagnostic_medical_system import DiagnosticMedicalSystem
import json

def demo_cas_clinique_1():
    """
    Cas clinique 1: Suspicion de paludisme
    """
    print("\n" + "="*80)
    print("CAS CLINIQUE 1: SUSPICION DE PALUDISME")
    print("="*80)
    
    # Symptômes du patient
    symptoms = [
        "fièvre élevée cyclique 39°C",
        "frissons intenses",
        "sueurs profuses",
        "céphalées sévères",
        "nausées et vomissements",
        "douleurs musculaires diffuses",
        "fatigue et prostration"
    ]
    
    print("Symptômes présentés par le patient:")
    for i, symptom in enumerate(symptoms, 1):
        print(f"  {i}. {symptom}")
    
    return symptoms

def demo_cas_clinique_2():
    """
    Cas clinique 2: Suspicion de pneumonie
    """
    print("\n" + "="*80)
    print("CAS CLINIQUE 2: SUSPICION DE PNEUMONIE")
    print("="*80)
    
    # Symptômes du patient
    symptoms = [
        "fièvre élevée avec frissons",
        "toux productive avec expectorations purulentes",
        "dyspnée et tachypnée",
        "douleurs thoraciques pleurétiques",
        "fatigue intense"
    ]
    
    print("Symptômes présentés par le patient:")
    for i, symptom in enumerate(symptoms, 1):
        print(f"  {i}. {symptom}")
    
    return symptoms

def demo_cas_clinique_3():
    """
    Cas clinique 3: Suspicion de diabète
    """
    print("\n" + "="*80)
    print("CAS CLINIQUE 3: SUSPICION DE DIABÈTE")
    print("="*80)
    
    # Symptômes du patient
    symptoms = [
        "polyurie abondante",
        "polydipsie intense",
        "polyphagie paradoxale",
        "amaigrissement rapide inexpliqué",
        "fatigue et asthénie",
        "vision floue"
    ]
    
    print("Symptômes présentés par le patient:")
    for i, symptom in enumerate(symptoms, 1):
        print(f"  {i}. {symptom}")
    
    return symptoms

def analyser_cas_clinique(diagnostic_system, symptoms, cas_name):
    """
    Analyse un cas clinique complet
    """
    print(f"\nANALYSE DU {cas_name}")
    print("-" * 50)
    
    # Prédiction des maladies
    predicted_diseases = diagnostic_system.predict_diseases_from_symptoms(symptoms)
    
    print("\nMALADIES PROBABLES (Top 5):")
    for i, disease in enumerate(predicted_diseases, 1):
        print(f"  {i}. {disease['maladie']}")
        print(f"     Probabilité: {disease['pourcentage']}")
        print()
    
    # Maladie la plus probable
    top_disease = predicted_diseases[0]
    print(f"DIAGNOSTIC LE PLUS PROBABLE: {top_disease['maladie']}")
    print(f"Confiance: {top_disease['pourcentage']}")
    
    # Analyses recommandées
    analyses = diagnostic_system.get_recommended_analyses(top_disease['maladie'])
    
    if analyses:
        print(f"\nANALYSES RECOMMANDÉES POUR {top_disease['maladie']}:")
        print("-" * 60)
        print(f"Analyses: {analyses['analyses']}")
        print(f"\nRésultats attendus: {analyses['resultats_attendus']}")
    
    return predicted_diseases, top_disease

def demo_confirmation_diagnostic():
    """
    Démonstration de la confirmation de diagnostic avec résultats d'analyses
    """
    print("\n" + "="*80)
    print("DÉMONSTRATION: CONFIRMATION DE DIAGNOSTIC")
    print("="*80)
    
    # Initialisation du système
    diagnostic_system = DiagnosticMedicalSystem()
    
    # Chargement des données
    print("Chargement des données...")
    diagnostic_system.load_data(
        '100_maladies_symptomes_complets (1).csv',
        '100_maladies_analyses_resultats.csv'
    )
    
    # Entraînement du modèle
    print("Entraînement du modèle...")
    accuracy = diagnostic_system.train_symptom_model()
    print(f"Précision du modèle: {accuracy:.1%}")
    
    # Cas de paludisme avec résultats d'analyses
    print("\n" + "="*60)
    print("CAS: CONFIRMATION DE PALUDISME")
    print("="*60)
    
    # Résultats d'analyses simulés pour le paludisme
    analysis_results = {
        "Frottis sanguin": "Plasmodium falciparum positif",
        "TDR paludisme": "antigène HRP2 positif",
        "NFS": "anémie normocytaire, thrombocytopénie",
        "CRP": "85 mg/L",
        "Bilirubine": "élevée"
    }
    
    print("Résultats d'analyses du patient:")
    for test, result in analysis_results.items():
        print(f"  - {test}: {result}")
    
    # Confirmation du diagnostic
    confirmation = diagnostic_system.confirm_diagnosis_with_results(
        "Paludisme (Malaria)", 
        analysis_results
    )
    
    print(f"\nRÉSULTAT DE LA CONFIRMATION:")
    print(f"Diagnostic confirmé: {'OUI' if confirmation['confirmation'] else 'NON'}")
    print(f"Score de confiance: {confirmation['pourcentage_confiance']}")
    
    return diagnostic_system

def demo_rapport_complet():
    """
    Génère un rapport de diagnostic complet
    """
    print("\n" + "="*80)
    print("GÉNÉRATION DE RAPPORT COMPLET")
    print("="*80)
    
    # Initialisation du système
    diagnostic_system = DiagnosticMedicalSystem()
    
    # Chargement des données
    diagnostic_system.load_data(
        '100_maladies_symptomes_complets (1).csv',
        '100_maladies_analyses_resultats.csv'
    )
    
    # Entraînement du modèle
    diagnostic_system.train_symptom_model()
    
    # Cas clinique complet
    symptoms = [
        "fièvre élevée cyclique",
        "frissons intenses",
        "sueurs profuses",
        "céphalées sévères",
        "nausées",
        "douleurs musculaires"
    ]
    
    # Prédiction
    predicted_diseases = diagnostic_system.predict_diseases_from_symptoms(symptoms)
    
    # Résultats d'analyses
    analysis_results = {
        "Frottis sanguin": "Plasmodium falciparum positif",
        "TDR": "positif",
        "NFS": "thrombocytopénie"
    }
    
    # Génération du rapport
    report = diagnostic_system.generate_diagnostic_report(
        symptoms,
        predicted_diseases,
        predicted_diseases[0]['maladie'],
        analysis_results
    )
    
    print(report)
    
    return diagnostic_system

def demo_statistiques_modele(diagnostic_system):
    """
    Affiche les statistiques du modèle
    """
    print("\n" + "="*80)
    print("STATISTIQUES DU MODÈLE")
    print("="*80)
    
    print(f"Nombre de maladies dans la base: {len(diagnostic_system.disease_list)}")
    print(f"Nombre de colonnes de symptômes: {len(diagnostic_system.symptom_columns)}")
    
    # Quelques exemples de maladies
    print("\nExemples de maladies dans la base:")
    for i, disease in enumerate(diagnostic_system.disease_list[:10], 1):
        print(f"  {i}. {disease}")
    
    if len(diagnostic_system.disease_list) > 10:
        print(f"  ... et {len(diagnostic_system.disease_list) - 10} autres")

def menu_interactif():
    """
    Menu interactif pour tester le système
    """
    print("\n" + "="*80)
    print("SYSTÈME D'AIDE AU DIAGNOSTIC MÉDICAL - MODE INTERACTIF")
    print("="*80)
    
    # Initialisation du système
    diagnostic_system = DiagnosticMedicalSystem()
    
    # Chargement des données
    print("Initialisation du système...")
    diagnostic_system.load_data(
        '100_maladies_symptomes_complets (1).csv',
        '100_maladies_analyses_resultats.csv'
    )
    
    # Entraînement du modèle
    print("Entraînement du modèle...")
    accuracy = diagnostic_system.train_symptom_model()
    print(f"Système prêt! Précision du modèle: {accuracy:.1%}")
    
    while True:
        print("\n" + "-"*60)
        print("MENU PRINCIPAL")
        print("-"*60)
        print("1. Saisir des symptômes pour diagnostic")
        print("2. Voir les analyses recommandées pour une maladie")
        print("3. Confirmer un diagnostic avec résultats d'analyses")
        print("4. Générer un rapport complet")
        print("5. Voir les statistiques du modèle")
        print("0. Quitter")
        
        choix = input("\nVotre choix: ").strip()
        
        if choix == "1":
            print("\nSAISIE DES SYMPTÔMES")
            print("-" * 20)
            print("Entrez les symptômes du patient (tapez 'fin' pour terminer):")
            
            symptoms = []
            while True:
                symptom = input(f"Symptôme {len(symptoms)+1}: ").strip()
                if symptom.lower() == 'fin' or not symptom:
                    break
                symptoms.append(symptom)
            
            if symptoms:
                predicted_diseases = diagnostic_system.predict_diseases_from_symptoms(symptoms)
                
                print(f"\nMALADIES PROBABLES:")
                for i, disease in enumerate(predicted_diseases, 1):
                    print(f"  {i}. {disease['maladie']} - {disease['pourcentage']}")
            else:
                print("Aucun symptôme saisi.")
        
        elif choix == "2":
            disease_name = input("\nNom de la maladie: ").strip()
            analyses = diagnostic_system.get_recommended_analyses(disease_name)
            
            if analyses:
                print(f"\nANALYSES POUR {analyses['maladie']}:")
                print(f"Analyses: {analyses['analyses']}")
                print(f"Résultats attendus: {analyses['resultats_attendus']}")
            else:
                print("Maladie non trouvée dans la base de données.")
        
        elif choix == "3":
            disease_name = input("\nNom de la maladie à confirmer: ").strip()
            
            print("Entrez les résultats d'analyses (format: test=résultat, tapez 'fin' pour terminer):")
            analysis_results = {}
            while True:
                result = input("Résultat: ").strip()
                if result.lower() == 'fin' or not result:
                    break
                if '=' in result:
                    key, value = result.split('=', 1)
                    analysis_results[key.strip()] = value.strip()
            
            if analysis_results:
                confirmation = diagnostic_system.confirm_diagnosis_with_results(
                    disease_name, analysis_results
                )
                
                print(f"\nRÉSULTAT:")
                print(f"Confirmé: {'OUI' if confirmation['confirmation'] else 'NON'}")
                print(f"Confiance: {confirmation['pourcentage_confiance']}")
            else:
                print("Aucun résultat saisi.")
        
        elif choix == "4":
            print("\nCette fonctionnalité nécessite d'avoir effectué une analyse complète.")
            print("Utilisez d'abord l'option 1 pour analyser des symptômes.")
        
        elif choix == "5":
            demo_statistiques_modele(diagnostic_system)
        
        elif choix == "0":
            print("Au revoir!")
            break
        
        else:
            print("Choix invalide. Veuillez réessayer.")

def main():
    """
    Fonction principale de démonstration
    """
    print("SYSTÈME D'AIDE AU DIAGNOSTIC MÉDICAL")
    print("Démonstration des fonctionnalités")
    print("="*80)
    
    # Initialisation du système
    diagnostic_system = DiagnosticMedicalSystem()
    
    # Chargement des données
    print("Chargement des données et entraînement du modèle...")
    diagnostic_system.load_data(
        '100_maladies_symptomes_complets (1).csv',
        '100_maladies_analyses_resultats.csv'
    )
    
    # Entraînement du modèle
    accuracy = diagnostic_system.train_symptom_model()
    print(f"Modèle entraîné avec une précision de {accuracy:.1%}")
    
    # Démonstration des cas cliniques
    print("\n" + "="*80)
    print("DÉMONSTRATION AVEC CAS CLINIQUES")
    print("="*80)
    
    # Cas clinique 1
    symptoms1 = demo_cas_clinique_1()
    analyser_cas_clinique(diagnostic_system, symptoms1, "CAS CLINIQUE 1")
    
    # Cas clinique 2
    symptoms2 = demo_cas_clinique_2()
    analyser_cas_clinique(diagnostic_system, symptoms2, "CAS CLINIQUE 2")
    
    # Cas clinique 3
    symptoms3 = demo_cas_clinique_3()
    analyser_cas_clinique(diagnostic_system, symptoms3, "CAS CLINIQUE 3")
    
    # Démonstration de confirmation
    demo_confirmation_diagnostic()
    
    # Statistiques du modèle
    demo_statistiques_modele(diagnostic_system)
    
    # Proposition du mode interactif
    print("\n" + "="*80)
    print("VOULEZ-VOUS TESTER LE MODE INTERACTIF?")
    print("="*80)
    
    choix = input("Lancer le mode interactif? (o/n): ").strip().lower()
    if choix in ['o', 'oui', 'y', 'yes']:
        menu_interactif()
    
    print("\nDémonstration terminée!")


if __name__ == "__main__":
    main()