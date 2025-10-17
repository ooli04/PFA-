# 📄 Générateur de CV Intelligent

Une application web moderne qui génère automatiquement des CV personnalisés selon le type de poste demandé.

## 🚀 Fonctionnalités

- **Génération automatique** de CV adaptés à différents types de postes
- **Interface intuitive** avec Streamlit
- **Templates personnalisés** pour chaque domaine professionnel
- **Export HTML** des CV générés
- **Design moderne et responsive**

## 📋 Types de postes supportés

- **Développeur** - Sections: Expérience, Compétences techniques, Projets, Formation, Certifications
- **Designer** - Sections: Portfolio, Compétences créatives, Outils, Formation, Réalisations
- **Marketing** - Sections: Expérience marketing, Compétences, Campagnes, Formation, Certifications
- **Commercial** - Sections: Expérience commerciale, Compétences, Résultats, Formation, Références
- **RH** - Sections: Expérience RH, Compétences, Projets RH, Formation, Certifications
- **Finance** - Sections: Expérience financière, Compétences, Analyses, Formation, Certifications

## 🛠️ Installation et utilisation

### Prérequis
- Python 3.7+
- pip

### Installation
```bash
# Cloner le projet (si nécessaire)
# cd /workspace

# Installer les dépendances
pip install -r requirements.txt
```

### Lancement
```bash
# Méthode 1: Script de lancement automatique
python run_cv_generator.py

# Méthode 2: Lancement direct avec Streamlit
streamlit run cv_generator.py
```

L'application sera accessible sur: http://localhost:8501

## 📖 Utilisation

1. **Sélectionnez le type de poste** dans la barre latérale
2. **Remplissez vos informations personnelles**:
   - Nom, email, téléphone, adresse
   - Profil professionnel
   - Compétences
   - Expériences professionnelles
   - Formations
3. **Cliquez sur "Générer le CV"** pour voir l'aperçu
4. **Téléchargez le CV** en format HTML

## 🎨 Personnalisation

L'application utilise des templates Jinja2 pour générer les CV. Chaque type de poste a:
- Des sections spécifiques
- Des mots-clés adaptés
- Un design optimisé pour le domaine

## 📁 Structure du projet

```
/workspace/
├── cv_generator.py          # Application principale
├── run_cv_generator.py      # Script de lancement
├── requirements.txt         # Dépendances Python
└── README_CV_Generator.md   # Documentation
```

## 🔧 Dépendances

- `streamlit` - Interface web
- `jinja2` - Moteur de templates
- `Pillow` - Traitement d'images

## 💡 Fonctionnalités avancées

- **Templates adaptatifs** selon le poste
- **Interface responsive** pour tous les écrans
- **Export HTML** avec styles CSS intégrés
- **Sauvegarde locale** des CV générés
- **Validation des données** en temps réel

## 🎯 Prochaines améliorations

- Export PDF des CV
- Plus de templates de design
- Intégration avec des APIs de job boards
- Sauvegarde en base de données
- Partage de CV par lien

---

*Créé avec ❤️ et Streamlit*