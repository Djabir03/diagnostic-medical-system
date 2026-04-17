#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Test de l'autocomplétion des analyses avec résultats possibles
"""

import requests
import json

def test_analyses_autocompletion():
    """
    Test de l'autocomplétion des analyses
    """
    base_url = "http://localhost:5000"
    
    print("🧪 TEST DE L'AUTOCOMPLÉTION DES ANALYSES")
    print("=" * 50)
    
    # Tests de différentes requêtes
    test_queries = [
        "nfs",
        "crp", 
        "glyc",
        "frottis",
        "hemoglobine"
    ]
    
    for query in test_queries:
        print(f"\n🔍 Test pour: '{query}'")
        
        try:
            response = requests.get(f"{base_url}/api/analyses/search", 
                                  params={'q': query})
            
            if response.status_code == 200:
                data = response.json()
                suggestions = data.get('suggestions', [])
                
                print(f"✅ {len(suggestions)} suggestions trouvées:")
                
                for i, suggestion in enumerate(suggestions[:10], 1):
                    if '=' in suggestion:
                        analysis, result = suggestion.split('=', 1)
                        print(f"   {i}. 🧪 {analysis} = 📊 {result}")
                    else:
                        print(f"   {i}. 🔬 {suggestion}")
                        
            else:
                print(f"❌ Erreur {response.status_code}: {response.text}")
                
        except Exception as e:
            print(f"❌ Erreur de connexion: {e}")
    
    print(f"\n" + "=" * 50)
    print("✅ Test terminé!")
    print("\n💡 Dans l'interface web:")
    print("   • Tapez le nom d'une analyse (ex: 'nfs')")
    print("   • Vous verrez les analyses seules ET avec résultats")
    print("   • Les analyses avec résultats sont en bleu/vert")
    print("   • Cliquez pour sélectionner directement")

if __name__ == "__main__":
    test_analyses_autocompletion()