#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Serveur web ultra-simple pour le système de diagnostic médical
"""

import http.server
import socketserver
import os
import json
import urllib.parse
import threading
import time
from diagnostic_medical_system import DiagnosticMedicalSystem

# Variables globales
diagnostic_system = None
model_loaded = False
loading_progress = 0

def load_model_background():
    """Charge le modèle en arrière-plan"""
    global diagnostic_system, model_loaded, loading_progress
    
    try:
        print("🔄 Chargement du modèle en cours...")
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
        
        print(f"✅ Modèle chargé! Précision: {accuracy:.1%}")
        
    except Exception as e:
        print(f"❌ Erreur modèle: {e}")
        loading_progress = -1

class SimpleHandler(http.server.SimpleHTTPRequestHandler):
    """Gestionnaire HTTP simple"""
    
    def do_GET(self):
        """Gère les requêtes GET"""
        print(f"GET: {self.path}")
        
        # Routes principales
        if self.path == '/':
            self.serve_html('templates/index.html')
        elif self.path == '/diagnostic':
            self.serve_html('templates/diagnostic.html')
        elif self.path == '/demo':
            self.serve_html('templates/demo.html')
        elif self.path == '/about':
            self.serve_html('templates/about.html')
        
        # Fichiers statiques
        elif self.path.startswith('/static/'):
            file_path = self.path[1:]  # Enlever le '/'
            self.serve_static(file_path)
        
        # API
        elif self.path == '/api/model_status':
            self.api_model_status()
        elif self.path.startswith('/api/symptoms/search'):
            self.api_symptoms_search()
        elif self.path.startswith('/api/analyses/search'):
            self.api_analyses_search()
        
        else:
            self.send_error(404, f"Page non trouvée: {self.path}")
    
    def do_POST(self):
        """Gère les requêtes POST"""
        print(f"POST: {self.path}")
        
        if self.path == '/api/load_model':
            self.api_load_model()
        elif self.path == '/api/predict':
            self.api_predict()
        elif self.path == '/api/predict/fast':
            self.api_predict_fast()
        else:
            self.send_error(404)
    
    def serve_html(self, file_path):
        """Sert un fichier HTML avec traitement des templates"""
        try:
            print(f"📄 Serving HTML: {file_path}")
            
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Traitement simple des templates Flask
            content = self.process_flask_template(content)
            
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.send_header('Content-Length', len(content.encode('utf-8')))
            self.end_headers()
            self.wfile.write(content.encode('utf-8'))
            
            print(f"✅ HTML servi: {file_path}")
            
        except FileNotFoundError:
            print(f"❌ Fichier non trouvé: {file_path}")
            self.send_error(404, f"Fichier non trouvé: {file_path}")
        except Exception as e:
            print(f"❌ Erreur HTML: {e}")
            self.send_error(500, str(e))
    
    def serve_static(self, file_path):
        """Sert un fichier statique"""
        try:
            print(f"📁 Serving static: {file_path}")
            
            # Déterminer le type de contenu
            if file_path.endswith('.css'):
                content_type = 'text/css'
            elif file_path.endswith('.js'):
                content_type = 'application/javascript'
            elif file_path.endswith('.png'):
                content_type = 'image/png'
            elif file_path.endswith('.jpg') or file_path.endswith('.jpeg'):
                content_type = 'image/jpeg'
            else:
                content_type = 'text/plain'
            
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            self.send_response(200)
            self.send_header('Content-Type', content_type + '; charset=utf-8')
            self.send_header('Content-Length', len(content.encode('utf-8')))
            self.end_headers()
            self.wfile.write(content.encode('utf-8'))
            
            print(f"✅ Static servi: {file_path}")
            
        except FileNotFoundError:
            print(f"❌ Static non trouvé: {file_path}")
            self.send_error(404)
        except Exception as e:
            print(f"❌ Erreur static: {e}")
            self.send_error(500)
    
    def process_flask_template(self, content):
        """Traite les templates Flask de base"""
        # Remplacer les url_for
        replacements = {
            "{{ url_for('static', filename='style.css') }}": "/static/style.css",
            "{{ url_for('static', filename='script.js') }}": "/static/script.js",
            "{{ url_for('index') }}": "/",
            "{{ url_for('diagnostic') }}": "/diagnostic",
            "{{ url_for('demo') }}": "/demo",
            "{{ url_for('about') }}": "/about"
        }
        
        for old, new in replacements.items():
            content = content.replace(old, new)
        
        # Traiter les extends
        if '{% extends "base.html" %}' in content:
            try:
                with open('templates/base.html', 'r', encoding='utf-8') as f:
                    base_content = f.read()
                
                # Appliquer les remplacements au template de base aussi
                for old, new in replacements.items():
                    base_content = base_content.replace(old, new)
                
                # Extraire le contenu des blocks
                title_match = self.extract_block(content, 'title')
                content_match = self.extract_block(content, 'content')
                scripts_match = self.extract_block(content, 'extra_scripts')
                
                # Remplacer dans le template de base
                if title_match:
                    base_content = base_content.replace('{% block title %}{% endblock %}', title_match)
                if content_match:
                    base_content = base_content.replace('{% block content %}{% endblock %}', content_match)
                if scripts_match:
                    base_content = base_content.replace('{% block extra_scripts %}{% endblock %}', scripts_match)
                
                content = base_content
                
            except FileNotFoundError:
                print("❌ base.html non trouvé")
        
        # Nettoyer les directives restantes
        content = content.replace('{% block content %}', '')
        content = content.replace('{% block title %}', '')
        content = content.replace('{% block extra_scripts %}', '')
        content = content.replace('{% block extra_head %}', '')
        content = content.replace('{% endblock %}', '')
        
        return content
    
    def extract_block(self, content, block_name):
        """Extrait le contenu d'un block Flask"""
        start_tag = f'{{% block {block_name} %}}'
        end_tag = '{% endblock %}'
        
        start_pos = content.find(start_tag)
        if start_pos == -1:
            return None
        
        start_pos += len(start_tag)
        end_pos = content.find(end_tag, start_pos)
        
        if end_pos == -1:
            return None
        
        return content[start_pos:end_pos].strip()
    
    def api_model_status(self):
        """API statut du modèle"""
        global model_loaded, loading_progress
        
        response = {
            'loaded': model_loaded,
            'progress': loading_progress,
            'error': loading_progress == -1
        }
        
        self.send_json(response)
    
    def api_load_model(self):
        """API chargement du modèle"""
        global loading_progress
        
        if not model_loaded and loading_progress == 0:
            thread = threading.Thread(target=load_model_background)
            thread.daemon = True
            thread.start()
        
        self.send_json({'status': 'loading_started'})
    
    def api_predict(self):
        """API prédiction"""
        global diagnostic_system, model_loaded
        
        if not model_loaded:
            self.send_json({'error': 'Modèle non chargé'}, 400)
            return
        
        try:
            data = self.get_json_data()
            symptoms = data.get('symptoms', [])
            
            if not symptoms:
                self.send_json({'error': 'Aucun symptôme'}, 400)
                return
            
            start_time = time.time()
            symptoms_clean = [s.strip() for s in symptoms if s.strip()]
            
            predictions = diagnostic_system.predict_diseases_from_symptoms(symptoms_clean)
            
            end_time = time.time()
            prediction_time = round((end_time - start_time) * 1000, 2)
            
            response = {
                'predictions': predictions,
                'symptoms_count': len(symptoms_clean),
                'prediction_time_ms': prediction_time,
                'fast_mode': False,
                'cache_used': prediction_time < 50
            }
            
            self.send_json(response)
            
        except Exception as e:
            print(f"❌ Erreur prédiction: {e}")
            self.send_json({'error': str(e)}, 500)
    
    def api_predict_fast(self):
        """API prédiction rapide"""
        global diagnostic_system, model_loaded
        
        if not model_loaded:
            self.send_json({'error': 'Modèle non chargé'}, 400)
            return
        
        try:
            data = self.get_json_data()
            symptoms = data.get('symptoms', [])
            
            if not symptoms:
                self.send_json({'error': 'Aucun symptôme'}, 400)
                return
            
            start_time = time.time()
            symptoms_clean = [s.strip() for s in symptoms if s.strip()]
            
            if hasattr(diagnostic_system, 'predict_diseases_fast'):
                predictions = diagnostic_system.predict_diseases_fast(symptoms_clean)
            else:
                predictions = diagnostic_system.predict_diseases_from_symptoms(symptoms_clean)
            
            end_time = time.time()
            prediction_time = round((end_time - start_time) * 1000, 2)
            
            response = {
                'predictions': predictions,
                'symptoms_count': len(symptoms_clean),
                'prediction_time_ms': prediction_time,
                'mode': 'ultra_fast'
            }
            
            self.send_json(response)
            
        except Exception as e:
            print(f"❌ Erreur prédiction rapide: {e}")
            self.send_json({'error': str(e)}, 500)
    
    def api_symptoms_search(self):
        """API recherche symptômes"""
        # Implémentation simplifiée
        self.send_json({'suggestions': ['fièvre', 'céphalées', 'fatigue', 'nausées']})
    
    def api_analyses_search(self):
        """API recherche analyses"""
        # Implémentation simplifiée
        self.send_json({'suggestions': ['NFS', 'CRP', 'Frottis sanguin', 'Glycémie']})
    
    def get_json_data(self):
        """Récupère les données JSON"""
        content_length = int(self.headers['Content-Length'])
        post_data = self.rfile.read(content_length)
        return json.loads(post_data.decode('utf-8'))
    
    def send_json(self, data, status_code=200):
        """Envoie une réponse JSON"""
        response = json.dumps(data, ensure_ascii=False)
        
        self.send_response(status_code)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', len(response.encode('utf-8')))
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        self.wfile.write(response.encode('utf-8'))

def main():
    """Fonction principale"""
    PORT = 8080
    
    print("🏥 SERVEUR DIAGNOSTIC MÉDICAL")
    print("=" * 40)
    print(f"🌐 URL: http://localhost:{PORT}")
    print("=" * 40)
    
    # Changer vers le répertoire du script
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    try:
        with socketserver.TCPServer(("", PORT), SimpleHandler) as httpd:
            print(f"✅ Serveur démarré sur le port {PORT}")
            print("🔄 Chargement automatique du modèle...")
            
            # Démarrer le chargement du modèle
            thread = threading.Thread(target=load_model_background)
            thread.daemon = True
            thread.start()
            
            print("📱 Ouvrez votre navigateur sur http://localhost:8080")
            print("🛑 Ctrl+C pour arrêter")
            print()
            
            httpd.serve_forever()
            
    except KeyboardInterrupt:
        print("\n🛑 Arrêt du serveur...")
    except Exception as e:
        print(f"❌ Erreur serveur: {e}")

if __name__ == '__main__':
    main()