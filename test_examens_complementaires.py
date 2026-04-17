#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Test de la fonctionnalité des examens complémentaires
"""

import requests
import json

def test_complementary_examinations():
    """
    Test des suggestions d'examens complémentaires
    """
    base_url = "http://localhost:5000"
    
    print("🔬 TEST DES EXAMENS COMPLÉMENTAIRES")
    print("=" * 50)
    
    # Cas de test avec différents symptômes
    test_cases = [
        {
            'name': 'Cas cardiovasculaire',
            'symptoms': [
                'douleur thoracique',
                'dyspnée',
                'palpitations',
                'fatigue'
            ]
        },
        {
            'name': 'Cas infectieux',
            'symptoms': [
                'fièvre élevée',
                'frissons',
                'céphalées',
                'nausées'
            ]
        }
    ]
    
    for test_case in test_cases:
        print(f"\n🧪 {test_case['name']}")
        print(f"Symptômes: {', '.join(test_case['symptoms'])}")
        
        try:
            response = requests.post(
                f"{base_url}/api/complementary_exams",
                json={
                    'symptoms': test_case['symptoms'],
                    'diseases': [],
                    'exclude_basic': False
                },
                headers={'Content-Type': 'application/json'}
            )
            
            if response.status_code == 200:
                data = response.json()
                
                print(f"✅ Réponse reçue")
                print(f"   Symptômes analysés: {data['symptoms_count']}")
                
                # Examens par catégorie
                print(f"\n📋 Examens par catégorie:")
                for category, exams in data['examinations_by_category'].items():
                    print(f"   • {category}: {len(exams)} examens")
                
            else:
                print(f"❌ Erreur {response.status_code}")
                
        except Exception as e:
            print(f"❌ Erreur: {e}")
    
    print(f"\n✅ Test terminé!")

if __name__ == "__main__":
    test_complementary_examinations()