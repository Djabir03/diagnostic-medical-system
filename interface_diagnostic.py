#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Interface utilisateur interactive pour le système de diagnostic médical
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from diagnostic_medical_system import DiagnosticMedicalSystem
import threading

class DiagnosticInterface:
    """
    Interface graphique pour le système de diagnostic médical
    """
    
    def __init__(self, root):
        self.root = root
        self.root.title("Système d'Aide au Diagnostic Médical")
        self.root.geometry("1200x800")
        
        # Initialisation du système de diagnostic
        self.diagnostic_system = DiagnosticMedicalSystem()
        self.model_loaded = False
        
        # Variables
        self.symptoms_var = tk.StringVar()
        self.selected_disease = tk.StringVar()
        
        self.setup_ui()
        
    def setup_ui(self):
        """
        Configure l'interface utilisateur
        """
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configuration du grid
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # Titre
        title_label = ttk.Label(main_frame, text="Système d'Aide au Diagnostic Médical", 
                               font=('Arial', 16, 'bold'))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # Section 1: Chargement des données
        self.setup_data_section(main_frame, 1)
        
        # Section 2: Saisie des symptômes
        self.setup_symptoms_section(main_frame, 2)
        
        # Section 3: Résultats du diagnostic
        self.setup_results_section(main_frame, 3)
        
        # Section 4: Analyses recommandées
        self.setup_analyses_section(main_frame, 4)
        
        # Section 5: Confirmation du diagnostic
        self.setup_confirmation_section(main_frame, 5)
        
        # Section 6: Rapport final
        self.setup_report_section(main_frame, 6)
        
    def setup_data_section(self, parent, row):
        """
        Section de chargement des données
        """
        # Frame pour le chargement des données
        data_frame = ttk.LabelFrame(parent, text="1. Chargement des Données", padding="10")
        data_frame.grid(row=row, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        data_frame.columnconfigure(1, weight=1)
        
        # Bouton de chargement
        load_btn = ttk.Button(data_frame, text="Charger et Entraîner le Modèle", 
                             command=self.load_and_train_model)
        load_btn.grid(row=0, column=0, padx=(0, 10))
        
        # Label de statut
        self.status_label = ttk.Label(data_frame, text="Modèle non chargé", 
                                     foreground="red")
        self.status_label.grid(row=0, column=1, sticky=tk.W)
        
        # Barre de progression
        self.progress_bar = ttk.Progressbar(data_frame, mode='indeterminate')
        self.progress_bar.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(10, 0))
        
    def setup_symptoms_section(self, parent, row):
        """
        Section de saisie des symptômes
        """
        symptoms_frame = ttk.LabelFrame(parent, text="2. Saisie des Symptômes du Patient", padding="10")
        symptoms_frame.grid(row=row, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        symptoms_frame.columnconfigure(0, weight=1)
        
        # Instructions
        instructions = ttk.Label(symptoms_frame, 
                               text="Entrez les symptômes du patient (un par ligne):")
        instructions.grid(row=0, column=0, sticky=tk.W, pady=(0, 5))
        
        # Zone de texte pour les symptômes
        self.symptoms_text = scrolledtext.ScrolledText(symptoms_frame, height=6, width=80)
        self.symptoms_text.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        
        # Bouton d'analyse
        analyze_btn = ttk.Button(symptoms_frame, text="Analyser les Symptômes", 
                               command=self.analyze_symptoms)
        analyze_btn.grid(row=2, column=0, sticky=tk.W)
        
    def setup_results_section(self, parent, row):
        """
        Section des résultats du diagnostic
        """
        results_frame = ttk.LabelFrame(parent, text="3. Maladies Probables", padding="10")
        results_frame.grid(row=row, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        results_frame.columnconfigure(0, weight=1)
        
        # Treeview pour afficher les résultats
        columns = ('Maladie', 'Probabilité')
        self.results_tree = ttk.Treeview(results_frame, columns=columns, show='headings', height=6)
        
        # Configuration des colonnes
        self.results_tree.heading('Maladie', text='Maladie')
        self.results_tree.heading('Probabilité', text='Probabilité (%)')
        self.results_tree.column('Maladie', width=400)
        self.results_tree.column('Probabilité', width=100)
        
        # Scrollbar pour le treeview
        scrollbar = ttk.Scrollbar(results_frame, orient=tk.VERTICAL, command=self.results_tree.yview)
        self.results_tree.configure(yscrollcommand=scrollbar.set)
        
        self.results_tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # Bind pour sélection
        self.results_tree.bind('<<TreeviewSelect>>', self.on_disease_select)
        
    def setup_analyses_section(self, parent, row):
        """
        Section des analyses recommandées
        """
        analyses_frame = ttk.LabelFrame(parent, text="4. Analyses Recommandées", padding="10")
        analyses_frame.grid(row=row, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        analyses_frame.columnconfigure(0, weight=1)
        
        # Zone de texte pour les analyses
        self.analyses_text = scrolledtext.ScrolledText(analyses_frame, height=8, width=80)
        self.analyses_text.grid(row=0, column=0, sticky=(tk.W, tk.E))
        
    def setup_confirmation_section(self, parent, row):
        """
        Section de confirmation du diagnostic
        """
        confirm_frame = ttk.LabelFrame(parent, text="5. Saisie des Résultats d'Analyses", padding="10")
        confirm_frame.grid(row=row, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        confirm_frame.columnconfigure(0, weight=1)
        
        # Instructions
        instructions = ttk.Label(confirm_frame, 
                               text="Entrez les résultats des analyses (format: nom_analyse=résultat, un par ligne):")
        instructions.grid(row=0, column=0, sticky=tk.W, pady=(0, 5))
        
        # Zone de texte pour les résultats
        self.results_text = scrolledtext.ScrolledText(confirm_frame, height=6, width=80)
        self.results_text.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        
        # Bouton de confirmation
        confirm_btn = ttk.Button(confirm_frame, text="Confirmer le Diagnostic", 
                               command=self.confirm_diagnosis)
        confirm_btn.grid(row=2, column=0, sticky=tk.W)
        
        # Label de résultat de confirmation
        self.confirmation_label = ttk.Label(confirm_frame, text="")
        self.confirmation_label.grid(row=3, column=0, sticky=tk.W, pady=(10, 0))
        
    def setup_report_section(self, parent, row):
        """
        Section du rapport final
        """
        report_frame = ttk.LabelFrame(parent, text="6. Rapport de Diagnostic", padding="10")
        report_frame.grid(row=row, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        report_frame.columnconfigure(0, weight=1)
        
        # Bouton de génération du rapport
        report_btn = ttk.Button(report_frame, text="Générer le Rapport Complet", 
                              command=self.generate_report)
        report_btn.grid(row=0, column=0, sticky=tk.W, pady=(0, 10))
        
        # Zone de texte pour le rapport
        self.report_text = scrolledtext.ScrolledText(report_frame, height=10, width=80)
        self.report_text.grid(row=1, column=0, sticky=(tk.W, tk.E))
        
    def load_and_train_model(self):
        """
        Charge les données et entraîne le modèle en arrière-plan
        """
        def load_task():
            try:
                self.progress_bar.start()
                self.status_label.config(text="Chargement des données...", foreground="orange")
                
                # Chargement des données
                self.diagnostic_system.load_data(
                    '100_maladies_symptomes_complets (1).csv',
                    '100_maladies_analyses_resultats.csv'
                )
                
                self.status_label.config(text="Entraînement du modèle...", foreground="orange")
                
                # Entraînement du modèle
                accuracy = self.diagnostic_system.train_symptom_model()
                
                self.progress_bar.stop()
                self.model_loaded = True
                self.status_label.config(
                    text=f"Modèle chargé avec succès (Précision: {accuracy:.1%})", 
                    foreground="green"
                )
                
            except Exception as e:
                self.progress_bar.stop()
                self.status_label.config(text=f"Erreur: {str(e)}", foreground="red")
                messagebox.showerror("Erreur", f"Erreur lors du chargement: {str(e)}")
        
        # Exécution en arrière-plan
        thread = threading.Thread(target=load_task)
        thread.daemon = True
        thread.start()
        
    def analyze_symptoms(self):
        """
        Analyse les symptômes saisis
        """
        if not self.model_loaded:
            messagebox.showwarning("Attention", "Veuillez d'abord charger et entraîner le modèle.")
            return
        
        # Récupération des symptômes
        symptoms_text = self.symptoms_text.get(1.0, tk.END).strip()
        if not symptoms_text:
            messagebox.showwarning("Attention", "Veuillez saisir au moins un symptôme.")
            return
        
        symptoms_list = [s.strip() for s in symptoms_text.split('\n') if s.strip()]
        
        try:
            # Prédiction des maladies
            predicted_diseases = self.diagnostic_system.predict_diseases_from_symptoms(symptoms_list)
            
            # Effacement des résultats précédents
            for item in self.results_tree.get_children():
                self.results_tree.delete(item)
            
            # Affichage des résultats
            for disease in predicted_diseases:
                self.results_tree.insert('', tk.END, values=(
                    disease['maladie'], 
                    f"{disease['probabilite']*100:.1f}"
                ))
                
        except Exception as e:
            messagebox.showerror("Erreur", f"Erreur lors de l'analyse: {str(e)}")
    
    def on_disease_select(self, event):
        """
        Gère la sélection d'une maladie dans la liste
        """
        selection = self.results_tree.selection()
        if selection:
            item = self.results_tree.item(selection[0])
            disease_name = item['values'][0]
            self.selected_disease.set(disease_name)
            
            # Récupération des analyses recommandées
            analyses = self.diagnostic_system.get_recommended_analyses(disease_name)
            
            if analyses:
                analyses_text = f"MALADIE: {analyses['maladie']}\n\n"
                analyses_text += f"ANALYSES RECOMMANDÉES:\n{analyses['analyses']}\n\n"
                analyses_text += f"RÉSULTATS ATTENDUS:\n{analyses['resultats_attendus']}"
                
                self.analyses_text.delete(1.0, tk.END)
                self.analyses_text.insert(1.0, analyses_text)
            else:
                self.analyses_text.delete(1.0, tk.END)
                self.analyses_text.insert(1.0, "Aucune analyse trouvée pour cette maladie.")
    
    def confirm_diagnosis(self):
        """
        Confirme le diagnostic basé sur les résultats d'analyses
        """
        if not self.selected_disease.get():
            messagebox.showwarning("Attention", "Veuillez sélectionner une maladie dans la liste.")
            return
        
        # Récupération des résultats d'analyses
        results_text = self.results_text.get(1.0, tk.END).strip()
        if not results_text:
            messagebox.showwarning("Attention", "Veuillez saisir les résultats d'analyses.")
            return
        
        # Parsing des résultats
        analysis_results = {}
        for line in results_text.split('\n'):
            if '=' in line:
                key, value = line.split('=', 1)
                analysis_results[key.strip()] = value.strip()
        
        try:
            # Confirmation du diagnostic
            confirmation = self.diagnostic_system.confirm_diagnosis_with_results(
                self.selected_disease.get(), 
                analysis_results
            )
            
            # Affichage du résultat
            if confirmation['confirmation']:
                self.confirmation_label.config(
                    text=f"✓ Diagnostic CONFIRMÉ (Confiance: {confirmation['pourcentage_confiance']})",
                    foreground="green"
                )
            else:
                self.confirmation_label.config(
                    text=f"✗ Diagnostic NON CONFIRMÉ (Confiance: {confirmation['pourcentage_confiance']})",
                    foreground="red"
                )
                
        except Exception as e:
            messagebox.showerror("Erreur", f"Erreur lors de la confirmation: {str(e)}")
    
    def generate_report(self):
        """
        Génère le rapport complet de diagnostic
        """
        # Récupération des symptômes
        symptoms_text = self.symptoms_text.get(1.0, tk.END).strip()
        symptoms_list = [s.strip() for s in symptoms_text.split('\n') if s.strip()]
        
        if not symptoms_list:
            messagebox.showwarning("Attention", "Aucun symptôme saisi.")
            return
        
        # Récupération des maladies probables
        diseases = []
        for item in self.results_tree.get_children():
            values = self.results_tree.item(item)['values']
            diseases.append({
                'maladie': values[0],
                'pourcentage': f"{values[1]}%"
            })
        
        if not diseases:
            messagebox.showwarning("Attention", "Aucune analyse de symptômes effectuée.")
            return
        
        # Récupération des résultats d'analyses
        results_text = self.results_text.get(1.0, tk.END).strip()
        analysis_results = {}
        if results_text:
            for line in results_text.split('\n'):
                if '=' in line:
                    key, value = line.split('=', 1)
                    analysis_results[key.strip()] = value.strip()
        
        try:
            # Génération du rapport
            report = self.diagnostic_system.generate_diagnostic_report(
                symptoms_list,
                diseases,
                self.selected_disease.get() if self.selected_disease.get() else None,
                analysis_results if analysis_results else None
            )
            
            # Affichage du rapport
            self.report_text.delete(1.0, tk.END)
            self.report_text.insert(1.0, report)
            
        except Exception as e:
            messagebox.showerror("Erreur", f"Erreur lors de la génération du rapport: {str(e)}")


def main():
    """
    Fonction principale pour lancer l'interface
    """
    root = tk.Tk()
    app = DiagnosticInterface(root)
    root.mainloop()


if __name__ == "__main__":
    main()