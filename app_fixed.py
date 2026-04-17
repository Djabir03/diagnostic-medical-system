#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Application web Flask pour le système de diagnostic médical
Version corrigée pour Python 3.14
"""

# Patch pour corriger le problème pkgutil.get_loader avec Python 3.14
import pkgutil
import importlib.util

def get_loader_patch(fullname):
    """Patch pour remplacer pkgutil.get_loader supprimé en Python 3.14"""
    try:
        spec = importlib.util.find_spec(fullname)
        return spec.loader if spec else None
    except (ImportError, AttributeError, ValueError):
        return None

# Appliquer le patch
if not hasattr(pkgutil, 'get_loader'):
    pkgutil.get_loader = get_loader_patch

from flask import Flask, render_template, request, jsonify, session
import os
import json
from diagnostic_medical_system import DiagnosticMedicalSystem
import threading
import time

app = Flask(__name__)
app.secret_key = 'diagnostic_medical_system_2024'

# Instance globale du système de diagnostic
diagnostic_system = None
model_loaded = False
loading_progress = 0

def load_model_background():
    """
    Charge le modèle en arrière-plan
    """
    global diagnostic_system, model_loaded, loading_progress
    
    try:
        loading_progress = 10
        diagnostic_system = DiagnosticMedicalSystem()
        
        loading_progress = 30
        diagnostic_system.load_data(
            '100_maladies_symptomes_complets (1).csv',
            '100_maladies_analyses_resultats.csv'
        )
        
        loading_progress = 70
        accuracy = diagnostic_system.train_symptom_model()
        
        loading_progress = 100
        model_loaded = True
        
        print(f"Modèle chargé avec succès! Précision: {accuracy:.1%}")
        
    except Exception as e:
        print(f"Erreur lors du chargement du modèle: {e}")
        loading_progress = -1

@app.route('/')
def index():
    """
    Page d'accueil
    """
    return render_template('index.html')

@app.route('/diagnostic')
def diagnostic():
    """
    Page principale de diagnostic
    """
    return render_template('diagnostic.html')

@app.route('/api/load_model', methods=['POST'])
def load_model():
    """
    API pour charger le modèle
    """
    global loading_progress
    
    if not model_loaded and loading_progress == 0:
        # Démarrer le chargement en arrière-plan
        thread = threading.Thread(target=load_model_background)
        thread.daemon = True
        thread.start()
    
    return jsonify({'status': 'loading_started'})

@app.route('/api/model_status')
def model_status():
    """
    API pour vérifier le statut du modèle
    """
    global model_loaded, loading_progress
    
    return jsonify({
        'loaded': model_loaded,
        'progress': loading_progress,
        'error': loading_progress == -1
    })

@app.route('/api/predict', methods=['POST'])
def predict_diseases():
    """
    API pour prédire les maladies (version optimisée)
    """
    global diagnostic_system, model_loaded
    
    if not model_loaded:
        return jsonify({'error': 'Modèle non chargé'}), 400
    
    data = request.get_json()
    symptoms = data.get('symptoms', [])
    fast_mode = data.get('fast_mode', True)  # Mode rapide par défaut
    
    if not symptoms:
        return jsonify({'error': 'Aucun symptôme fourni'}), 400
    
    try:
        import time
        start_time = time.time()
        
        # Nettoyage des symptômes
        symptoms_clean = [s.strip() for s in symptoms if s.strip()]
        
        # Prédiction avec mode rapide ou standard
        if fast_mode and hasattr(diagnostic_system, 'predict_diseases_fast'):
            predictions = diagnostic_system.predict_diseases_fast(symptoms_clean)
        else:
            predictions = diagnostic_system.predict_diseases_from_symptoms(symptoms_clean)
        
        end_time = time.time()
        prediction_time = round((end_time - start_time) * 1000, 2)  # en millisecondes
        
        # Stockage en session pour utilisation ultérieure
        session['last_symptoms'] = symptoms_clean
        session['last_predictions'] = predictions
        session['prediction_time'] = prediction_time
        
        return jsonify({
            'predictions': predictions,
            'symptoms_count': len(symptoms_clean),
            'prediction_time_ms': prediction_time,
            'fast_mode': fast_mode,
            'cache_used': prediction_time < 50  # Indicateur si le cache a été utilisé
        })
        
    except Exception as e:
        return jsonify({'error': f'Erreur lors de la prédiction: {str(e)}'}), 500

@app.route('/api/predict/fast', methods=['POST'])
def predict_diseases_fast():
    """
    API pour prédiction ultra-rapide (mode approximatif)
    """
    global diagnostic_system, model_loaded
    
    if not model_loaded:
        return jsonify({'error': 'Modèle non chargé'}), 400
    
    data = request.get_json()
    symptoms = data.get('symptoms', [])
    
    if not symptoms:
        return jsonify({'error': 'Aucun symptôme fourni'}), 400
    
    try:
        import time
        start_time = time.time()
        
        # Nettoyage des symptômes
        symptoms_clean = [s.strip() for s in symptoms if s.strip()]
        
        # Prédiction ultra-rapide
        if hasattr(diagnostic_system, 'predict_diseases_fast'):
            predictions = diagnostic_system.predict_diseases_fast(symptoms_clean)
        else:
            predictions = diagnostic_system.predict_diseases_from_symptoms(symptoms_clean)
        
        end_time = time.time()
        prediction_time = round((end_time - start_time) * 1000, 2)
        
        return jsonify({
            'predictions': predictions,
            'symptoms_count': len(symptoms_clean),
            'prediction_time_ms': prediction_time,
            'mode': 'ultra_fast'
        })
        
    except Exception as e:
        return jsonify({'error': f'Erreur lors de la prédiction rapide: {str(e)}'}), 500

@app.route('/api/cache/stats')
def get_cache_stats():
    """
    API pour récupérer les statistiques du cache
    """
    global diagnostic_system, model_loaded
    
    if not model_loaded:
        return jsonify({'error': 'Modèle non chargé'}), 400
    
    try:
        stats = diagnostic_system.get_cache_stats()
        return jsonify(stats)
    except Exception as e:
        return jsonify({'error': f'Erreur: {str(e)}'}), 500

@app.route('/api/cache/clear', methods=['POST'])
def clear_cache():
    """
    API pour vider le cache
    """
    global diagnostic_system, model_loaded
    
    if not model_loaded:
        return jsonify({'error': 'Modèle non chargé'}), 400
    
    try:
        diagnostic_system.clear_cache()
        return jsonify({'message': 'Cache vidé avec succès'})
    except Exception as e:
        return jsonify({'error': f'Erreur: {str(e)}'}), 500

@app.route('/api/analyses/<disease_name>')
def get_analyses(disease_name):
    """
    API pour récupérer les analyses recommandées
    """
    global diagnostic_system, model_loaded
    
    if not model_loaded:
        return jsonify({'error': 'Modèle non chargé'}), 400
    
    try:
        # Debug pour voir le problème
        print(f"🔍 Recherche d'analyses pour: '{disease_name}'")
        diagnostic_system.debug_disease_matching(disease_name)
        
        analyses = diagnostic_system.get_recommended_analyses(disease_name)
        
        if analyses:
            print(f"✅ Analyses trouvées pour: '{disease_name}'")
            return jsonify(analyses)
        else:
            print(f"❌ Aucune analyse trouvée pour: '{disease_name}'")
            # Retourner les maladies disponibles pour debug
            available_diseases = diagnostic_system.get_available_diseases_for_analysis()
            return jsonify({
                'error': 'Maladie non trouvée',
                'searched_disease': disease_name,
                'available_diseases_count': len(available_diseases),
                'sample_diseases': available_diseases[:10] if available_diseases else []
            }), 404
            
    except Exception as e:
        print(f"❌ Erreur lors de la recherche d'analyses: {e}")
        return jsonify({'error': f'Erreur: {str(e)}'}), 500

@app.route('/api/confirm', methods=['POST'])
def confirm_diagnosis():
    """
    API pour confirmer un diagnostic
    """
    global diagnostic_system, model_loaded
    
    if not model_loaded:
        return jsonify({'error': 'Modèle non chargé'}), 400
    
    data = request.get_json()
    disease_name = data.get('disease_name')
    analysis_results = data.get('analysis_results', {})
    
    if not disease_name:
        return jsonify({'error': 'Nom de maladie requis'}), 400
    
    try:
        confirmation = diagnostic_system.confirm_diagnosis_with_results(
            disease_name, 
            analysis_results
        )
        
        # Stockage en session
        session['last_confirmation'] = confirmation
        session['last_disease'] = disease_name
        session['last_results'] = analysis_results
        
        return jsonify(confirmation)
        
    except Exception as e:
        return jsonify({'error': f'Erreur: {str(e)}'}), 500

@app.route('/api/report', methods=['POST'])
def generate_report():
    """
    API pour générer un rapport
    """
    global diagnostic_system, model_loaded
    
    if not model_loaded:
        return jsonify({'error': 'Modèle non chargé'}), 400
    
    try:
        # Récupération des données de session
        symptoms = session.get('last_symptoms', [])
        predictions = session.get('last_predictions', [])
        selected_disease = session.get('last_disease')
        analysis_results = session.get('last_results', {})
        
        if not symptoms or not predictions:
            return jsonify({'error': 'Aucune analyse préalable trouvée'}), 400
        
        # Génération du rapport
        report = diagnostic_system.generate_diagnostic_report(
            symptoms,
            predictions,
            selected_disease,
            analysis_results if analysis_results else None
        )
        
        return jsonify({'report': report})
        
    except Exception as e:
        return jsonify({'error': f'Erreur: {str(e)}'}), 500

@app.route('/api/diseases')
def get_diseases():
    """
    API pour récupérer la liste des maladies
    """
    global diagnostic_system, model_loaded
    
    if not model_loaded:
        return jsonify({'error': 'Modèle non chargé'}), 400
    
    try:
        diseases = diagnostic_system.disease_list
        return jsonify({'diseases': diseases, 'count': len(diseases)})
        
    except Exception as e:
        return jsonify({'error': f'Erreur: {str(e)}'}), 500

@app.route('/api/symptoms')
def get_symptoms():
    """
    API pour récupérer la liste des symptômes pour l'autocomplétion
    """
    global diagnostic_system, model_loaded
    
    if not model_loaded:
        return jsonify({'error': 'Modèle non chargé'}), 400
    
    try:
        # Extraire tous les symptômes uniques de la base de données
        symptoms_set = set()
        
        for _, row in diagnostic_system.diseases_data.iterrows():
            for col in diagnostic_system.symptom_columns:
                symptom = str(row[col]).strip()
                if symptom and symptom != 'nan' and len(symptom) > 3:
                    # Nettoyer et diviser les symptômes composés
                    symptom_parts = symptom.replace('(', ' ').replace(')', ' ').replace(',', ' ')
                    words = symptom_parts.split()
                    
                    # Ajouter le symptôme complet
                    symptoms_set.add(symptom.lower())
                    
                    # Ajouter des mots-clés individuels significatifs
                    for word in words:
                        word = word.strip().lower()
                        if len(word) > 3 and word not in ['avec', 'sans', 'puis', 'lors', 'après', 'avant']:
                            symptoms_set.add(word)
        
        symptoms_list = sorted(list(symptoms_set))
        return jsonify({'symptoms': symptoms_list, 'count': len(symptoms_list)})
        
    except Exception as e:
        return jsonify({'error': f'Erreur: {str(e)}'}), 500

@app.route('/api/symptoms/search')
def search_symptoms():
    """
    API pour rechercher des symptômes par terme
    """
    global diagnostic_system, model_loaded
    
    if not model_loaded:
        return jsonify({'error': 'Modèle non chargé'}), 400
    
    query = request.args.get('q', '').lower().strip()
    if len(query) < 2:
        return jsonify({'suggestions': []})
    
    try:
        # Extraire tous les symptômes
        symptoms_set = set()
        
        for _, row in diagnostic_system.diseases_data.iterrows():
            for col in diagnostic_system.symptom_columns:
                symptom = str(row[col]).strip()
                if symptom and symptom != 'nan' and len(symptom) > 3:
                    symptoms_set.add(symptom)
        
        # Filtrer les symptômes qui correspondent à la requête
        suggestions = []
        for symptom in symptoms_set:
            if query in symptom.lower():
                suggestions.append(symptom)
        
        # Trier par pertinence (ceux qui commencent par la requête en premier)
        suggestions.sort(key=lambda x: (not x.lower().startswith(query), len(x), x.lower()))
        
        return jsonify({'suggestions': suggestions[:10]})  # Limiter à 10 suggestions
        
    except Exception as e:
        return jsonify({'error': f'Erreur: {str(e)}'}), 500

@app.route('/api/analyses/search')
def search_analyses():
    """
    API pour rechercher des analyses par terme avec leurs résultats possibles
    """
    global diagnostic_system, model_loaded
    
    if not model_loaded:
        return jsonify({'error': 'Modèle non chargé'}), 400
    
    query = request.args.get('q', '').lower().strip()
    if len(query) < 2:
        return jsonify({'suggestions': []})
    
    try:
        # Dictionnaire pour stocker les analyses et leurs résultats possibles
        analyses_results = {}
        
        # Extraire toutes les analyses et leurs résultats
        for _, row in diagnostic_system.analyses_data.iterrows():
            analyses_text = str(row['Analyses_biologiques_et_examens'])
            results_text = str(row['Résultats_attendus'])
            
            if analyses_text and analyses_text != 'nan' and results_text and results_text != 'nan':
                # Diviser les analyses par les séparateurs communs
                analyses_parts = analyses_text.replace(';', ',').split(',')
                
                for analysis in analyses_parts:
                    analysis = analysis.strip()
                    if len(analysis) > 2:
                        # Nettoyer le nom de l'analyse
                        clean_analysis = analysis.lower()
                        
                        # Extraire les résultats possibles pour cette analyse
                        if clean_analysis not in analyses_results:
                            analyses_results[clean_analysis] = set()
                        
                        # Ajouter les résultats de cette ligne
                        results_parts = results_text.replace(';', ',').replace(':', ',').split(',')
                        for result in results_parts:
                            result = result.strip()
                            if len(result) > 2 and result.lower() not in ['normal', 'négatif', 'positif']:
                                analyses_results[clean_analysis].add(result)
        
        suggestions = []
        
        # Chercher les analyses qui correspondent à la requête
        for analysis, results in analyses_results.items():
            if query in analysis:
                # Ajouter l'analyse seule
                suggestions.append(analysis)
                
                # Ajouter l'analyse avec ses résultats possibles
                for result in list(results)[:5]:  # Limiter à 5 résultats par analyse
                    suggestion = f"{analysis}={result}"
                    suggestions.append(suggestion)
        
        # Ajouter aussi les analyses simples sans résultats
        simple_analyses = set()
        for _, row in diagnostic_system.analyses_data.iterrows():
            analyses_text = str(row['Analyses_biologiques_et_examens'])
            if analyses_text and analyses_text != 'nan':
                analyses_parts = analyses_text.replace(';', ',').split(',')
                for analysis in analyses_parts:
                    analysis = analysis.strip()
                    if len(analysis) > 2 and query in analysis.lower():
                        simple_analyses.add(analysis)
        
        # Ajouter les analyses simples
        for analysis in simple_analyses:
            if analysis.lower() not in [s.split('=')[0] for s in suggestions]:
                suggestions.append(analysis)
        
        # Trier par pertinence
        suggestions.sort(key=lambda x: (
            not x.lower().startswith(query),  # Ceux qui commencent par la requête en premier
            '=' not in x,  # Les analyses avec résultats en premier
            len(x),  # Les plus courts en premier
            x.lower()
        ))
        
        return jsonify({'suggestions': suggestions[:15]})  # Limiter à 15 suggestions
        
    except Exception as e:
        print(f"❌ Erreur recherche analyses: {e}")
        return jsonify({'error': f'Erreur: {str(e)}'}), 500

@app.route('/api/complementary_exams', methods=['POST'])
def get_complementary_examinations():
    """
    API pour obtenir des suggestions d'examens complémentaires
    """
    global diagnostic_system, model_loaded
    
    if not model_loaded:
        return jsonify({'error': 'Modèle non chargé'}), 400
    
    data = request.get_json()
    symptoms = data.get('symptoms', [])
    diseases = data.get('diseases', [])
    exclude_basic = data.get('exclude_basic', False)
    
    if not symptoms:
        return jsonify({'error': 'Aucun symptôme fourni'}), 400
    
    try:
        # Nettoyer les symptômes
        symptoms_clean = [s.strip() for s in symptoms if s.strip()]
        
        # Obtenir les suggestions d'examens
        examinations = diagnostic_system.get_complementary_examinations(
            symptoms_clean, 
            diseases, 
            exclude_basic
        )
        
        # Obtenir les priorités
        priorities = diagnostic_system.get_examination_priority(symptoms_clean, diseases)
        
        return jsonify({
            'examinations_by_category': examinations,
            'examinations_by_priority': priorities,
            'symptoms_count': len(symptoms_clean),
            'diseases_considered': len(diseases) if diseases else 0
        })
        
    except Exception as e:
        print(f"❌ Erreur examens complémentaires: {e}")
        return jsonify({'error': f'Erreur: {str(e)}'}), 500

@app.route('/api/examination_details/<exam_name>')
def get_examination_details(exam_name):
    """
    API pour obtenir les détails d'un examen spécifique
    """
    # Base de données simple des examens
    exam_details = {
        'NFS': {
            'nom_complet': 'Numération Formule Sanguine',
            'description': 'Analyse du sang pour compter les différents types de cellules sanguines',
            'indications': ['Anémie', 'Infection', 'Troubles hématologiques'],
            'preparation': 'Aucune préparation particulière',
            'duree': '15 minutes',
            'cout_approximatif': '15-25€'
        },
        'CRP': {
            'nom_complet': 'Protéine C-réactive',
            'description': 'Marqueur d\'inflammation dans le sang',
            'indications': ['Infection', 'Inflammation', 'Suivi thérapeutique'],
            'preparation': 'Aucune préparation particulière',
            'duree': '10 minutes',
            'cout_approximatif': '10-15€'
        },
        'ECG': {
            'nom_complet': 'Électrocardiogramme',
            'description': 'Enregistrement de l\'activité électrique du cœur',
            'indications': ['Douleur thoracique', 'Palpitations', 'Dyspnée'],
            'preparation': 'Éviter les crèmes sur la peau',
            'duree': '10-15 minutes',
            'cout_approximatif': '25-35€'
        }
        # Ajouter d'autres examens selon les besoins
    }
    
    # Recherche flexible
    exam_key = None
    for key in exam_details.keys():
        if key.lower() in exam_name.lower() or exam_name.lower() in key.lower():
            exam_key = key
            break
    
    if exam_key:
        return jsonify(exam_details[exam_key])
    else:
        return jsonify({
            'nom_complet': exam_name,
            'description': 'Examen médical spécialisé',
            'indications': ['Selon indication médicale'],
            'preparation': 'Consulter votre médecin',
            'duree': 'Variable',
            'cout_approximatif': 'Variable'
        })

@app.route('/api/analyses/results/<analysis_name>')
def get_analysis_results(analysis_name):
    """
    API pour récupérer les résultats possibles d'une analyse spécifique
    """
    global diagnostic_system, model_loaded
    
    if not model_loaded:
        return jsonify({'error': 'Modèle non chargé'}), 400
    
    try:
        results_set = set()
        
        # Chercher dans toutes les lignes du fichier d'analyses
        for _, row in diagnostic_system.analyses_data.iterrows():
            analyses_text = str(row['Analyses_biologiques_et_examens'])
            results_text = str(row['Résultats_attendus'])
            
            if analyses_text and analyses_text != 'nan' and results_text and results_text != 'nan':
                # Vérifier si cette ligne contient l'analyse recherchée
                if analysis_name.lower() in analyses_text.lower():
                    # Extraire les résultats possibles
                    results_parts = results_text.replace(';', ',').replace(':', ',').split(',')
                    for result in results_parts:
                        result = result.strip()
                        if len(result) > 2:
                            results_set.add(result)
        
        # Nettoyer et trier les résultats
        results_list = sorted(list(results_set))
        
        return jsonify({
            'analysis': analysis_name,
            'possible_results': results_list,
            'count': len(results_list)
        })
        
    except Exception as e:
        print(f"❌ Erreur récupération résultats: {e}")
        return jsonify({'error': f'Erreur: {str(e)}'}), 500

@app.route('/demo')
def demo():
    """
    Page de démonstration avec cas cliniques
    """
    return render_template('demo.html')

@app.route('/api/demo_cases')
def get_demo_cases():
    """
    API pour récupérer les cas de démonstration
    """
    demo_cases = [
        {
            'id': 'paludisme',
            'name': 'Cas de Paludisme',
            'description': 'Patient présentant une fièvre cyclique avec frissons',
            'symptoms': [
                'fièvre élevée cyclique 39°C',
                'frissons intenses',
                'sueurs profuses',
                'céphalées sévères',
                'nausées et vomissements',
                'douleurs musculaires diffuses',
                'fatigue et prostration'
            ]
        },
        {
            'id': 'pneumonie',
            'name': 'Cas de Pneumonie',
            'description': 'Patient avec toux productive et dyspnée',
            'symptoms': [
                'fièvre élevée avec frissons',
                'toux productive avec expectorations purulentes',
                'dyspnée et tachypnée',
                'douleurs thoraciques pleurétiques',
                'fatigue intense'
            ]
        },
        {
            'id': 'diabete',
            'name': 'Cas de Diabète',
            'description': 'Patient avec syndrome polyuro-polydipsique',
            'symptoms': [
                'polyurie abondante',
                'polydipsie intense',
                'polyphagie paradoxale',
                'amaigrissement rapide inexpliqué',
                'fatigue et asthénie',
                'vision floue'
            ]
        }
    ]
    
    return jsonify({'cases': demo_cases})

@app.route('/about')
def about():
    """
    Page à propos du système
    """
    return render_template('about.html')

if __name__ == '__main__':
    print("🏥 Système de Diagnostic Médical - Interface Web")
    print("=" * 50)
    print("Démarrage du serveur web...")
    print("Accédez à l'application sur: http://localhost:5000")
    print("=" * 50)
    
    app.run(debug=True, host='0.0.0.0', port=5000)