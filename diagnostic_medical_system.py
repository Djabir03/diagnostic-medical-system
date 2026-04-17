#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Système d'aide au diagnostic médical utilisant l'apprentissage automatique
Développé pour assister les médecins dans le processus de diagnostic
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
from sklearn.feature_extraction.text import TfidfVectorizer
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

class DiagnosticMedicalSystem:
    """
    Système d'aide au diagnostic médical basé sur l'apprentissage automatique
    """
    
    def __init__(self):
        self.symptom_model = None
        self.analysis_model = None
        self.scaler = StandardScaler()
        self.label_encoder = LabelEncoder()
        self.vectorizer = TfidfVectorizer(max_features=1000, stop_words='english')
        self.diseases_data = None
        self.analyses_data = None
        self.symptom_columns = []
        self.disease_list = []
        
        # Cache pour optimiser les performances
        self._vectorized_cache = {}
        self._prediction_cache = {}
        self._model_ready = False
        self._feature_matrix = None
        self._disease_labels = None
        
    def load_data(self, symptoms_file, analyses_file):
        """
        Charge et prétraite les données des fichiers CSV
        
        Args:
            symptoms_file (str): Chemin vers le fichier des symptômes
            analyses_file (str): Chemin vers le fichier des analyses
        """
        print("Chargement des données...")
        
        # Chargement des données de symptômes
        self.diseases_data = pd.read_csv(symptoms_file, encoding='utf-8')
        print(f"Données de symptômes chargées: {self.diseases_data.shape}")
        
        # Chargement des données d'analyses
        self.analyses_data = pd.read_csv(analyses_file, encoding='utf-8')
        print(f"Données d'analyses chargées: {self.analyses_data.shape}")
        
        # Nettoyage et préparation des données
        self._preprocess_data()
        
    def _preprocess_data(self):
        """
        Prétraite les données pour l'entraînement des modèles
        """
        print("Prétraitement des données...")
        
        # Identification des colonnes de symptômes
        self.symptom_columns = [col for col in self.diseases_data.columns 
                               if col.startswith('Symptôme_')]
        
        # Liste des maladies
        self.disease_list = self.diseases_data['Maladie'].unique().tolist()
        
        # Nettoyage des données manquantes
        self.diseases_data = self.diseases_data.fillna('')
        self.analyses_data = self.analyses_data.fillna('')
        
        print(f"Nombre de maladies: {len(self.disease_list)}")
        print(f"Nombre de symptômes par maladie: {len(self.symptom_columns)}")
        
    def prepare_symptom_features(self):
        """
        Prépare les caractéristiques pour l'entraînement du modèle de symptômes
        """
        print("Préparation des caractéristiques de symptômes...")
        
        # Création d'une matrice de symptômes avec augmentation des données
        symptom_matrix = []
        labels = []
        
        for _, row in self.diseases_data.iterrows():
            # Concaténation de tous les symptômes pour cette maladie
            symptoms_text = ' '.join([str(row[col]) for col in self.symptom_columns if pd.notna(row[col])])
            
            # Ajout de l'exemple original
            symptom_matrix.append(symptoms_text)
            labels.append(row['Maladie'])
            
            # Augmentation des données : créer des variations
            # Variation 1: mélanger l'ordre des symptômes
            symptoms_list = [str(row[col]) for col in self.symptom_columns if pd.notna(row[col]) and str(row[col]).strip()]
            if len(symptoms_list) > 1:
                import random
                random.seed(42)  # Pour la reproductibilité
                shuffled_symptoms = symptoms_list.copy()
                random.shuffle(shuffled_symptoms)
                symptom_matrix.append(' '.join(shuffled_symptoms))
                labels.append(row['Maladie'])
                
                # Variation 2: prendre seulement une partie des symptômes
                if len(symptoms_list) > 3:
                    partial_symptoms = symptoms_list[:len(symptoms_list)//2 + 1]
                    symptom_matrix.append(' '.join(partial_symptoms))
                    labels.append(row['Maladie'])
        
        # Vectorisation TF-IDF des symptômes
        X = self.vectorizer.fit_transform(symptom_matrix)
        y = self.label_encoder.fit_transform(labels)
        
        return X.toarray(), y
    
    def train_symptom_model(self):
        """
        Entraîne le modèle de prédiction basé sur les symptômes avec optimisations
        """
        print("Entraînement du modèle de symptômes...")
        
        X, y = self.prepare_symptom_features()
        
        # Division des données (sans stratification car chaque classe n'a qu'un exemple)
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )
        
        # Entraînement avec Random Forest optimisé
        self.symptom_model = RandomForestClassifier(
            n_estimators=50,  # Réduit de 100 à 50 pour plus de vitesse
            max_depth=8,      # Réduit de 10 à 8
            random_state=42,
            class_weight='balanced',
            n_jobs=-1,        # Utilise tous les CPU disponibles
            max_features='sqrt'  # Optimisation pour la vitesse
        )
        
        self.symptom_model.fit(X_train, y_train)
        
        # Pré-calculer la matrice de caractéristiques pour accélérer les prédictions
        self._prepare_prediction_cache()
        
        # Évaluation
        y_pred = self.symptom_model.predict(X_test)
        accuracy = accuracy_score(y_test, y_pred)
        
        print(f"Précision du modèle de symptômes: {accuracy:.3f}")
        print("Optimisations de performance activées ✓")
        
        self._model_ready = True
        return accuracy
    
    def _prepare_prediction_cache(self):
        """
        Pré-calcule les données pour accélérer les prédictions
        """
        print("Préparation du cache de prédiction...")
        
        # Pré-calculer toutes les matrices de caractéristiques possibles
        symptom_matrix = []
        labels = []
        
        for _, row in self.diseases_data.iterrows():
            symptoms_text = ' '.join([str(row[col]) for col in self.symptom_columns if pd.notna(row[col])])
            symptom_matrix.append(symptoms_text)
            labels.append(row['Maladie'])
        
        # Stocker la matrice pré-vectorisée
        self._feature_matrix = self.vectorizer.transform(symptom_matrix).toarray()
        self._disease_labels = self.label_encoder.transform(labels)
        
        print("Cache de prédiction prêt ✓")
    
    def predict_diseases_from_symptoms(self, symptoms_list, top_n=5):
        """
        Prédit les maladies probables à partir d'une liste de symptômes (version optimisée)
        
        Args:
            symptoms_list (list): Liste des symptômes du patient
            top_n (int): Nombre de maladies à retourner
            
        Returns:
            list: Liste des maladies probables avec leurs probabilités
        """
        if self.symptom_model is None or not self._model_ready:
            raise ValueError("Le modèle de symptômes n'est pas entraîné")
        
        # Créer une clé de cache basée sur les symptômes
        cache_key = '|'.join(sorted(symptoms_list)).lower()
        
        # Vérifier le cache
        if cache_key in self._prediction_cache:
            print("Résultat trouvé dans le cache ⚡")
            return self._prediction_cache[cache_key][:top_n]
        
        # Préparation optimisée du texte des symptômes
        symptoms_text = ' '.join(symptoms_list)
        
        # Vectorisation rapide
        X_input = self.vectorizer.transform([symptoms_text]).toarray()
        
        # Prédiction optimisée avec probabilités
        probabilities = self.symptom_model.predict_proba(X_input)[0]
        
        # Récupération rapide des top N prédictions
        top_indices = np.argpartition(probabilities, -top_n)[-top_n:]
        top_indices = top_indices[np.argsort(probabilities[top_indices])[::-1]]
        
        results = []
        for idx in top_indices:
            disease = self.label_encoder.inverse_transform([idx])[0]
            probability = probabilities[idx]
            results.append({
                'maladie': disease,
                'probabilite': probability,
                'pourcentage': f"{probability * 100:.1f}%"
            })
        
        # Mettre en cache le résultat
        self._prediction_cache[cache_key] = results
        
        # Limiter la taille du cache (garder seulement les 100 dernières prédictions)
        if len(self._prediction_cache) > 100:
            # Supprimer les plus anciennes entrées
            oldest_keys = list(self._prediction_cache.keys())[:-50]
            for key in oldest_keys:
                del self._prediction_cache[key]
        
        return results
    
    def predict_diseases_fast(self, symptoms_list, top_n=5):
        """
        Version ultra-rapide de prédiction (utilise des approximations pour la vitesse)
        
        Args:
            symptoms_list (list): Liste des symptômes du patient
            top_n (int): Nombre de maladies à retourner
            
        Returns:
            list: Liste des maladies probables avec leurs probabilités
        """
        if not self._model_ready:
            return self.predict_diseases_from_symptoms(symptoms_list, top_n)
        
        # Vectorisation du texte d'entrée
        symptoms_text = ' '.join(symptoms_list).lower()
        X_input = self.vectorizer.transform([symptoms_text]).toarray()
        
        # Calcul de similarité cosinus rapide avec la matrice pré-calculée
        from sklearn.metrics.pairwise import cosine_similarity
        
        similarities = cosine_similarity(X_input, self._feature_matrix)[0]
        
        # Récupération des indices des maladies les plus similaires
        top_indices = np.argpartition(similarities, -top_n)[-top_n:]
        top_indices = top_indices[np.argsort(similarities[top_indices])[::-1]]
        
        results = []
        for idx in top_indices:
            disease_idx = self._disease_labels[idx]
            disease = self.label_encoder.inverse_transform([disease_idx])[0]
            similarity = similarities[idx]
            
            # Convertir la similarité en pseudo-probabilité
            probability = min(similarity * 2, 1.0)  # Normalisation approximative
            
            results.append({
                'maladie': disease,
                'probabilite': probability,
                'pourcentage': f"{probability * 100:.1f}%"
            })
        
        return results
    
    def get_recommended_analyses(self, disease_name):
        """
        Récupère les analyses recommandées pour une maladie donnée
        
        Args:
            disease_name (str): Nom de la maladie
            
        Returns:
            dict: Analyses et résultats attendus
        """
        # Essayer d'abord une correspondance exacte
        disease_row = self.analyses_data[
            self.analyses_data['Maladie'].str.contains(disease_name, case=False, na=False, regex=False)
        ]
        
        # Si pas trouvé, essayer une correspondance plus flexible
        if disease_row.empty:
            # Nettoyer le nom de la maladie (enlever caractères spéciaux)
            import re
            clean_disease_name = re.sub(r'[^\w\s]', '', disease_name.lower())
            
            # Chercher dans les maladies nettoyées
            for idx, row in self.analyses_data.iterrows():
                clean_row_name = re.sub(r'[^\w\s]', '', str(row['Maladie']).lower())
                
                # Correspondance partielle
                if clean_disease_name in clean_row_name or clean_row_name in clean_disease_name:
                    return {
                        'maladie': row['Maladie'],
                        'analyses': row['Analyses_biologiques_et_examens'],
                        'resultats_attendus': row['Résultats_attendus']
                    }
                
                # Correspondance par mots-clés principaux
                disease_words = clean_disease_name.split()
                row_words = clean_row_name.split()
                
                # Si au moins 50% des mots correspondent
                if disease_words and row_words:
                    matching_words = sum(1 for word in disease_words if any(word in row_word or row_word in word for row_word in row_words))
                    if matching_words >= len(disease_words) * 0.5:
                        return {
                            'maladie': row['Maladie'],
                            'analyses': row['Analyses_biologiques_et_examens'],
                            'resultats_attendus': row['Résultats_attendus']
                        }
            
            return None
        
        row = disease_row.iloc[0]
        return {
            'maladie': row['Maladie'],
            'analyses': row['Analyses_biologiques_et_examens'],
            'resultats_attendus': row['Résultats_attendus']
        }
    
    def get_available_diseases_for_analysis(self):
        """
        Retourne la liste des maladies disponibles dans le fichier d'analyses
        """
        if self.analyses_data is not None:
            return self.analyses_data['Maladie'].tolist()
        return []
    
    def get_complementary_examinations(self, symptoms_list, top_diseases=None, exclude_basic=False):
        """
        Suggère des examens complémentaires basés sur les symptômes et maladies probables
        
        Args:
            symptoms_list (list): Liste des symptômes du patient
            top_diseases (list): Liste des maladies probables (optionnel)
            exclude_basic (bool): Exclure les examens de base (NFS, CRP, etc.)
            
        Returns:
            dict: Examens suggérés par catégorie
        """
        if not symptoms_list:
            return {}
        
        # Examens de base recommandés pour la plupart des cas
        basic_exams = {
            'Examens biologiques de base': [
                'NFS (Numération Formule Sanguine)',
                'CRP (Protéine C-réactive)',
                'VS (Vitesse de Sédimentation)',
                'Glycémie à jeun',
                'Créatininémie',
                'Transaminases (ALAT, ASAT)'
            ]
        }
        
        # Examens spécialisés basés sur les symptômes
        symptom_based_exams = {}
        
        # Analyser les symptômes pour suggérer des examens
        symptoms_text = ' '.join(symptoms_list).lower()
        
        # Examens cardiovasculaires
        cardio_keywords = ['douleur thoracique', 'dyspnée', 'palpitation', 'œdème', 'fatigue cardiaque']
        if any(keyword in symptoms_text for keyword in cardio_keywords):
            symptom_based_exams['Examens cardiovasculaires'] = [
                'ECG (Électrocardiogramme)',
                'Échocardiographie',
                'Troponines',
                'BNP ou NT-proBNP',
                'Radiographie thoracique'
            ]
        
        # Examens neurologiques
        neuro_keywords = ['céphalée', 'vertige', 'convulsion', 'paralysie', 'trouble vision']
        if any(keyword in symptoms_text for keyword in neuro_keywords):
            symptom_based_exams['Examens neurologiques'] = [
                'Scanner cérébral',
                'IRM cérébrale',
                'EEG (Électroencéphalogramme)',
                'Ponction lombaire',
                'Doppler des vaisseaux du cou'
            ]
        
        # Examens digestifs
        digestif_keywords = ['nausée', 'vomissement', 'diarrhée', 'douleur abdominale', 'constipation']
        if any(keyword in symptoms_text for keyword in digestif_keywords):
            symptom_based_exams['Examens digestifs'] = [
                'Échographie abdominale',
                'Fibroscopie gastrique',
                'Coloscopie',
                'Scanner abdomino-pelvien',
                'Recherche Helicobacter pylori'
            ]
        
        # Examens respiratoires
        respir_keywords = ['toux', 'dyspnée', 'expectoration', 'douleur thoracique']
        if any(keyword in symptoms_text for keyword in respir_keywords):
            symptom_based_exams['Examens respiratoires'] = [
                'Radiographie thoracique',
                'Scanner thoracique',
                'EFR (Épreuves Fonctionnelles Respiratoires)',
                'Gazométrie artérielle',
                'Recherche BK dans les crachats'
            ]
        
        # Examens infectieux
        infect_keywords = ['fièvre', 'frisson', 'sueur', 'fatigue', 'douleur']
        if any(keyword in symptoms_text for keyword in infect_keywords):
            symptom_based_exams['Examens infectieux'] = [
                'Hémocultures',
                'ECBU (Examen Cytobactériologique des Urines)',
                'Procalcitonine',
                'Sérologies virales',
                'Frottis sanguin (paludisme)'
            ]
        
        # Examens endocriniens
        endocrino_keywords = ['polyurie', 'polydipsie', 'amaigrissement', 'prise de poids', 'fatigue']
        if any(keyword in symptoms_text for keyword in endocrino_keywords):
            symptom_based_exams['Examens endocriniens'] = [
                'TSH, T3, T4',
                'HbA1c (Hémoglobine glyquée)',
                'Cortisol',
                'Insulinémie',
                'Bilan lipidique'
            ]
        
        # Ajouter des examens basés sur les maladies probables
        if top_diseases:
            disease_based_exams = self._get_disease_specific_exams(top_diseases)
            for category, exams in disease_based_exams.items():
                if category in symptom_based_exams:
                    # Fusionner sans doublons
                    existing_exams = set(symptom_based_exams[category])
                    new_exams = set(exams)
                    symptom_based_exams[category] = list(existing_exams.union(new_exams))
                else:
                    symptom_based_exams[category] = exams
        
        # Combiner tous les examens
        all_exams = {}
        
        if not exclude_basic:
            all_exams.update(basic_exams)
        
        all_exams.update(symptom_based_exams)
        
        return all_exams
    
    def _get_disease_specific_exams(self, diseases_list):
        """
        Retourne des examens spécifiques basés sur les maladies probables
        """
        disease_exams = {}
        
        for disease_info in diseases_list[:3]:  # Prendre les 3 maladies les plus probables
            disease_name = disease_info['maladie'].lower()
            
            # Examens spécifiques par maladie
            if 'diabète' in disease_name:
                disease_exams.setdefault('Examens spécialisés', []).extend([
                    'Test HGPO (Hyperglycémie Provoquée Orale)',
                    'Microalbuminurie',
                    'Fond d\'œil'
                ])
            
            elif 'paludisme' in disease_name or 'malaria' in disease_name:
                disease_exams.setdefault('Examens spécialisés', []).extend([
                    'Frottis sanguin épais et mince',
                    'Test de diagnostic rapide (TDR)',
                    'PCR Plasmodium'
                ])
            
            elif 'pneumonie' in disease_name:
                disease_exams.setdefault('Examens spécialisés', []).extend([
                    'Radiographie thoracique face et profil',
                    'Recherche d\'antigènes pneumocoque/légionelle',
                    'Procalcitonine'
                ])
            
            elif 'hépatite' in disease_name:
                disease_exams.setdefault('Examens spécialisés', []).extend([
                    'Sérologies hépatites A, B, C',
                    'Échographie hépatique',
                    'Bilirubine totale et conjuguée'
                ])
            
            elif 'tuberculose' in disease_name:
                disease_exams.setdefault('Examens spécialisés', []).extend([
                    'Recherche BK dans les crachats',
                    'Test tuberculinique (IDR)',
                    'Interferon Gamma Release Assay (IGRA)'
                ])
        
        return disease_exams
    
    def get_examination_priority(self, symptoms_list, diseases_list):
        """
        Détermine la priorité des examens (urgent, important, complémentaire)
        """
        symptoms_text = ' '.join(symptoms_list).lower()
        
        priority_exams = {
            'Urgent (< 24h)': [],
            'Important (< 48h)': [],
            'Complémentaire (< 1 semaine)': []
        }
        
        # Examens urgents
        urgent_keywords = ['douleur thoracique', 'dyspnée sévère', 'convulsion', 'fièvre élevée']
        if any(keyword in symptoms_text for keyword in urgent_keywords):
            priority_exams['Urgent (< 24h)'].extend([
                'ECG',
                'Radiographie thoracique',
                'NFS + CRP',
                'Troponines'
            ])
        
        # Examens importants
        important_keywords = ['fièvre', 'douleur', 'fatigue intense']
        if any(keyword in symptoms_text for keyword in important_keywords):
            priority_exams['Important (< 48h)'].extend([
                'NFS complète',
                'CRP',
                'Hémocultures',
                'ECBU'
            ])
        
        # Examens complémentaires
        priority_exams['Complémentaire (< 1 semaine)'].extend([
            'Bilan hépatique',
            'Bilan rénal',
            'Bilan lipidique',
            'TSH'
        ])
        
        return priority_exams
    
    def debug_disease_matching(self, disease_name):
        """
        Debug pour voir pourquoi une maladie n'est pas trouvée
        """
        print(f"🔍 Debug pour la maladie: '{disease_name}'")
        
        if self.analyses_data is None:
            print("❌ Données d'analyses non chargées")
            return
        
        available_diseases = self.analyses_data['Maladie'].tolist()
        print(f"📋 Nombre de maladies disponibles: {len(available_diseases)}")
        
        # Chercher des correspondances partielles
        matches = []
        for disease in available_diseases:
            if disease_name.lower() in disease.lower() or disease.lower() in disease_name.lower():
                matches.append(disease)
        
        if matches:
            print(f"✅ Correspondances trouvées: {matches}")
        else:
            print(f"❌ Aucune correspondance trouvée pour '{disease_name}'")
            print("📝 Quelques maladies disponibles:")
            for i, disease in enumerate(available_diseases[:10]):
                print(f"   {i+1}. {disease}")
    
    def confirm_diagnosis_with_results(self, disease_name, analysis_results):
        """
        Confirme ou infirme un diagnostic basé sur les résultats d'analyses
        
        Args:
            disease_name (str): Nom de la maladie suspectée
            analysis_results (dict): Résultats des analyses du patient
            
        Returns:
            dict: Confirmation du diagnostic avec score de confiance
        """
        recommended_analyses = self.get_recommended_analyses(disease_name)
        
        if not recommended_analyses:
            return {
                'confirmation': False,
                'score_confiance': 0.0,
                'pourcentage_confiance': "0.0%",
                'message': "Maladie non trouvée dans la base de données"
            }
        
        # Analyse simple basée sur la correspondance des mots-clés
        expected_results = recommended_analyses['resultats_attendus'].lower()
        
        # Score basé sur la présence de résultats attendus
        matches = 0
        total_checks = 0
        
        for test, result in analysis_results.items():
            total_checks += 1
            if str(result).lower() in expected_results:
                matches += 1
        
        confidence_score = matches / total_checks if total_checks > 0 else 0.0
        
        return {
            'confirmation': confidence_score > 0.5,
            'score_confiance': confidence_score,
            'pourcentage_confiance': f"{confidence_score * 100:.1f}%",
            'analyses_recommandees': recommended_analyses
        }
    
    def generate_diagnostic_report(self, symptoms, top_diseases, selected_disease=None, analysis_results=None):
        """
        Génère un rapport de diagnostic complet
        
        Args:
            symptoms (list): Symptômes du patient
            top_diseases (list): Maladies probables
            selected_disease (str): Maladie sélectionnée pour investigation
            analysis_results (dict): Résultats d'analyses si disponibles
            
        Returns:
            str: Rapport de diagnostic formaté
        """
        report = "=" * 60 + "\n"
        report += "RAPPORT DE DIAGNOSTIC MÉDICAL\n"
        report += "=" * 60 + "\n\n"
        
        # Symptômes présentés
        report += "SYMPTÔMES PRÉSENTÉS:\n"
        report += "-" * 20 + "\n"
        for i, symptom in enumerate(symptoms, 1):
            report += f"{i}. {symptom}\n"
        report += "\n"
        
        # Maladies probables
        report += "MALADIES PROBABLES:\n"
        report += "-" * 18 + "\n"
        for i, disease in enumerate(top_diseases, 1):
            report += f"{i}. {disease['maladie']} - {disease['pourcentage']}\n"
        report += "\n"
        
        # Analyses recommandées
        if selected_disease:
            analyses_info = self.get_recommended_analyses(selected_disease)
            if analyses_info:
                report += f"ANALYSES RECOMMANDÉES POUR: {selected_disease}\n"
                report += "-" * 40 + "\n"
                report += f"Analyses: {analyses_info['analyses']}\n\n"
                report += f"Résultats attendus: {analyses_info['resultats_attendus']}\n\n"
        
        # Confirmation du diagnostic
        if analysis_results and selected_disease:
            confirmation = self.confirm_diagnosis_with_results(selected_disease, analysis_results)
            report += "CONFIRMATION DU DIAGNOSTIC:\n"
            report += "-" * 26 + "\n"
            report += f"Diagnostic confirmé: {'OUI' if confirmation['confirmation'] else 'NON'}\n"
            report += f"Score de confiance: {confirmation['pourcentage_confiance']}\n\n"
        
        report += "AVERTISSEMENT:\n"
        report += "-" * 12 + "\n"
        report += "Ce système est un outil d'aide au diagnostic uniquement.\n"
        report += "Il ne remplace pas l'expertise médicale professionnelle.\n"
        report += "Consultez toujours un médecin qualifié pour un diagnostic définitif.\n"
        
        return report
    
    def clear_cache(self):
        """
        Vide le cache de prédiction
        """
        self._prediction_cache.clear()
        self._vectorized_cache.clear()
        print("Cache vidé ✓")
    
    def get_cache_stats(self):
        """
        Retourne les statistiques du cache
        """
        return {
            'prediction_cache_size': len(self._prediction_cache),
            'vectorized_cache_size': len(self._vectorized_cache),
            'model_ready': self._model_ready
        }
        """
        Sauvegarde le modèle entraîné
        """
        import joblib
        model_data = {
            'symptom_model': self.symptom_model,
            'vectorizer': self.vectorizer,
            'label_encoder': self.label_encoder,
            'disease_list': self.disease_list
        }
        joblib.dump(model_data, filepath)
        print(f"Modèle sauvegardé dans {filepath}")
    
    def load_model(self, filepath):
        """
        Charge un modèle pré-entraîné
        """
        import joblib
        model_data = joblib.load(filepath)
        self.symptom_model = model_data['symptom_model']
        self.vectorizer = model_data['vectorizer']
        self.label_encoder = model_data['label_encoder']
        self.disease_list = model_data['disease_list']
        print(f"Modèle chargé depuis {filepath}")


def main():
    """
    Fonction principale pour démonstration du système
    """
    # Initialisation du système
    diagnostic_system = DiagnosticMedicalSystem()
    
    # Chargement des données
    diagnostic_system.load_data(
        '100_maladies_symptomes_complets (1).csv',
        '100_maladies_analyses_resultats.csv'
    )
    
    # Entraînement du modèle
    accuracy = diagnostic_system.train_symptom_model()
    
    # Exemple d'utilisation
    print("\n" + "="*60)
    print("EXEMPLE D'UTILISATION DU SYSTÈME")
    print("="*60)
    
    # Symptômes d'exemple
    symptoms_example = [
        "fièvre élevée",
        "céphalées intenses",
        "douleurs musculaires",
        "frissons",
        "fatigue"
    ]
    
    print(f"\nSymptômes du patient: {', '.join(symptoms_example)}")
    
    # Prédiction des maladies
    predicted_diseases = diagnostic_system.predict_diseases_from_symptoms(symptoms_example)
    
    print("\nMaladies probables:")
    for disease in predicted_diseases:
        print(f"- {disease['maladie']}: {disease['pourcentage']}")
    
    # Analyses recommandées pour la maladie la plus probable
    top_disease = predicted_diseases[0]['maladie']
    analyses = diagnostic_system.get_recommended_analyses(top_disease)
    
    if analyses:
        print(f"\nAnalyses recommandées pour {top_disease}:")
        print(f"- {analyses['analyses']}")
    
    # Génération du rapport
    report = diagnostic_system.generate_diagnostic_report(
        symptoms_example, 
        predicted_diseases, 
        top_disease
    )
    
    print("\n" + report)
    
    # Sauvegarde du modèle
    diagnostic_system.save_model('diagnostic_model.pkl')


if __name__ == "__main__":
    main()