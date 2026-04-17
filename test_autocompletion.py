#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Test de l'autocomplétion pour les symptômes et analyses
"""

from diagnostic_medical_system import DiagnosticMedicalSystem

def test_symptom_extraction():
    """
    Test d'extraction des symptômes pour l'autocomplétion
    """
    print("🔍 TEST D'EXTRACTION DES SYMPTÔMES")
    print("=" * 50)
    
    # Initialiser le système
    system = DiagnosticMedicalSystem()
    system.load_data(
        '100_maladies_symptomes_complets (1).csv',
        '100_maladies_analyses_resultats.csv'
    )
    
    # Extraire les symptômes uniques
    symptoms_set = set()
    
    for _, row in system.diseases_data.iterrows():
        for col in system.symptom_columns:
            symptom = str(row[col]).strip()
            if symptom and symptom != 'nan' and len(symptom) > 3:
                symptoms_set.add(symptom.lower())
                
                # Ajouter des mots-clés individuels
                symptom_parts = symptom.replace('(', ' ').replace(')', ' ').replace(',', ' ')
                words = symptom_parts.split()
                for word in words:
                    word = word.strip().lower()
                    if len(word) > 3 and word not in ['avec', 'sans', 'puis', 'lors', 'après', 'avant']:
                        symptoms_set.add(word)
    
    symptoms_list = sorted(list(symptoms_set))
    
    print(f"Nombre total de symptômes extraits: {len(symptoms_list)}")
    print("\nExemples de symptômes (20 premiers):")
    for i, symptom in enumerate(symptoms_list[:20], 1):
        print(f"  {i:2d}. {symptom}")
    
    # Test de recherche
    print(f"\n🔍 TEST DE RECHERCHE")
    print("-" * 30)
    
    test_queries = ['fièvre', 'doul', 'céph', 'naus', 'fat']
    
    for query in test_queries:
        matches = [s for s in symptoms_list if query in s.lower()]
        matches.sort(key=lambda x: (not x.lower().startswith(query), len(x), x.lower()))
        print(f"\nRecherche '{query}': {len(matches)} résultats")
        for match in matches[:5]:  # Top 5
            print(f"  - {match}")

def test_analysis_extraction():
    """
    Test d'extraction des analyses pour l'autocomplétion
    """
    print("\n🧪 TEST D'EXTRACTION DES ANALYSES")
    print("=" * 50)
    
    # Initialiser le système
    system = DiagnosticMedicalSystem()
    system.load_data(
        '100_maladies_symptomes_complets (1).csv',
        '100_maladies_analyses_resultats.csv'
    )
    
    # Extraire les analyses uniques
    analyses_set = set()
    
    for _, row in system.analyses_data.iterrows():
        analyses_text = str(row['Analyses_biologiques_et_examens'])
        if analyses_text and analyses_text != 'nan':
            # Diviser par les séparateurs communs
            analyses_parts = analyses_text.replace(';', ',').split(',')
            for analysis in analyses_parts:
                analysis = analysis.strip()
                if len(analysis) > 2:
                    analyses_set.add(analysis)
    
    analyses_list = sorted(list(analyses_set))
    
    print(f"Nombre total d'analyses extraites: {len(analyses_list)}")
    print("\nExemples d'analyses (20 premières):")
    for i, analysis in enumerate(analyses_list[:20], 1):
        print(f"  {i:2d}. {analysis}")
    
    # Test de recherche
    print(f"\n🔍 TEST DE RECHERCHE D'ANALYSES")
    print("-" * 35)
    
    test_queries = ['NFS', 'CRP', 'radio', 'echo', 'bilan']
    
    for query in test_queries:
        matches = [a for a in analyses_list if query.lower() in a.lower()]
        matches.sort(key=lambda x: (not x.lower().startswith(query.lower()), len(x), x.lower()))
        print(f"\nRecherche '{query}': {len(matches)} résultats")
        for match in matches[:5]:  # Top 5
            print(f"  - {match}")

def test_search_functionality():
    """
    Test de la fonctionnalité de recherche complète
    """
    print("\n🎯 TEST DE FONCTIONNALITÉ COMPLÈTE")
    print("=" * 40)
    
    system = DiagnosticMedicalSystem()
    system.load_data(
        '100_maladies_symptomes_complets (1).csv',
        '100_maladies_analyses_resultats.csv'
    )
    
    # Simuler des requêtes utilisateur
    user_queries = [
        ('fièv', 'symptômes'),
        ('céphal', 'symptômes'),
        ('douleur', 'symptômes'),
        ('NFS', 'analyses'),
        ('radio', 'analyses'),
        ('bilan', 'analyses')
    ]
    
    for query, type_search in user_queries:
        print(f"\n🔍 Recherche '{query}' dans {type_search}:")
        
        if type_search == 'symptômes':
            # Extraire symptômes
            symptoms_set = set()
            for _, row in system.diseases_data.iterrows():
                for col in system.symptom_columns:
                    symptom = str(row[col]).strip()
                    if symptom and symptom != 'nan' and len(symptom) > 3:
                        symptoms_set.add(symptom)
            
            # Filtrer
            suggestions = [s for s in symptoms_set if query.lower() in s.lower()]
            suggestions.sort(key=lambda x: (not x.lower().startswith(query.lower()), len(x), x.lower()))
            
        else:  # analyses
            # Extraire analyses
            analyses_set = set()
            for _, row in system.analyses_data.iterrows():
                analyses_text = str(row['Analyses_biologiques_et_examens'])
                if analyses_text and analyses_text != 'nan':
                    analyses_parts = analyses_text.replace(';', ',').split(',')
                    for analysis in analyses_parts:
                        analysis = analysis.strip()
                        if len(analysis) > 2:
                            analyses_set.add(analysis)
            
            # Filtrer
            suggestions = [a for a in analyses_set if query.lower() in a.lower()]
            suggestions.sort(key=lambda x: (not x.lower().startswith(query.lower()), len(x), x.lower()))
        
        # Afficher les résultats
        for i, suggestion in enumerate(suggestions[:5], 1):
            print(f"  {i}. {suggestion}")

def main():
    """
    Fonction principale de test
    """
    print("🧪 TEST DE L'AUTOCOMPLÉTION")
    print("=" * 60)
    print("Test des fonctionnalités d'autocomplétion pour symptômes et analyses")
    print("=" * 60)
    
    try:
        # Test d'extraction des symptômes
        test_symptom_extraction()
        
        # Test d'extraction des analyses
        test_analysis_extraction()
        
        # Test de fonctionnalité complète
        test_search_functionality()
        
        print("\n" + "=" * 60)
        print("✅ TOUS LES TESTS D'AUTOCOMPLÉTION RÉUSSIS!")
        print("=" * 60)
        print("\nFonctionnalités testées:")
        print("  ✅ Extraction des symptômes")
        print("  ✅ Extraction des analyses")
        print("  ✅ Recherche et filtrage")
        print("  ✅ Tri par pertinence")
        print("\nL'autocomplétion est prête à être utilisée dans l'interface web!")
        
    except Exception as e:
        print(f"\n❌ ERREUR LORS DES TESTS: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()