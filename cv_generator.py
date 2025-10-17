import streamlit as st
import json
import os
from datetime import datetime
from jinja2 import Template
import base64
from io import BytesIO

class CVGenerator:
    def __init__(self):
        self.templates = {
            "Développeur": {
                "sections": ["Expérience", "Compétences techniques", "Projets", "Formation", "Certifications"],
                "keywords": ["programmation", "développement", "code", "logiciel", "application", "web", "mobile", "base de données"]
            },
            "Designer": {
                "sections": ["Portfolio", "Compétences créatives", "Outils", "Formation", "Réalisations"],
                "keywords": ["design", "créatif", "graphique", "UI/UX", "illustration", "branding", "typographie"]
            },
            "Marketing": {
                "sections": ["Expérience marketing", "Compétences", "Campagnes", "Formation", "Certifications"],
                "keywords": ["marketing", "communication", "publicité", "stratégie", "analytics", "social media", "SEO"]
            },
            "Commercial": {
                "sections": ["Expérience commerciale", "Compétences", "Résultats", "Formation", "Références"],
                "keywords": ["vente", "commercial", "client", "négociation", "relation client", "prospection"]
            },
            "RH": {
                "sections": ["Expérience RH", "Compétences", "Projets RH", "Formation", "Certifications"],
                "keywords": ["ressources humaines", "recrutement", "formation", "gestion", "administration", "paie"]
            },
            "Finance": {
                "sections": ["Expérience financière", "Compétences", "Analyses", "Formation", "Certifications"],
                "keywords": ["finance", "comptabilité", "analyse", "budget", "audit", "gestion", "risque"]
            }
        }
    
    def generate_cv_template(self, poste, infos_personnelles):
        """Génère un template de CV adapté au poste"""
        template_data = self.templates.get(poste, self.templates["Développeur"])
        
        # Template HTML pour le CV
        html_template = """
        <!DOCTYPE html>
        <html lang="fr">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>CV - {{ nom }}</title>
            <style>
                body {
                    font-family: 'Arial', sans-serif;
                    line-height: 1.6;
                    margin: 0;
                    padding: 20px;
                    background-color: #f5f5f5;
                }
                .container {
                    max-width: 800px;
                    margin: 0 auto;
                    background: white;
                    padding: 30px;
                    border-radius: 10px;
                    box-shadow: 0 0 20px rgba(0,0,0,0.1);
                }
                .header {
                    text-align: center;
                    border-bottom: 3px solid #2c3e50;
                    padding-bottom: 20px;
                    margin-bottom: 30px;
                }
                .header h1 {
                    color: #2c3e50;
                    margin: 0;
                    font-size: 2.5em;
                }
                .header p {
                    color: #7f8c8d;
                    margin: 5px 0;
                    font-size: 1.1em;
                }
                .section {
                    margin-bottom: 25px;
                }
                .section h2 {
                    color: #2c3e50;
                    border-bottom: 2px solid #3498db;
                    padding-bottom: 5px;
                    font-size: 1.3em;
                }
                .section h3 {
                    color: #34495e;
                    margin-bottom: 5px;
                }
                .section p, .section li {
                    color: #555;
                    margin-bottom: 8px;
                }
                .skills {
                    display: flex;
                    flex-wrap: wrap;
                    gap: 10px;
                }
                .skill {
                    background: #3498db;
                    color: white;
                    padding: 5px 15px;
                    border-radius: 20px;
                    font-size: 0.9em;
                }
                .experience-item, .education-item {
                    margin-bottom: 15px;
                    padding-left: 20px;
                    border-left: 3px solid #ecf0f1;
                }
                .date {
                    color: #7f8c8d;
                    font-style: italic;
                    font-size: 0.9em;
                }
                .contact-info {
                    display: flex;
                    justify-content: space-around;
                    flex-wrap: wrap;
                    margin-top: 15px;
                }
                .contact-item {
                    margin: 5px;
                }
            </style>
        </head>
        <body>
            <div class="container">
                <div class="header">
                    <h1>{{ nom }}</h1>
                    <p>{{ titre_poste }}</p>
                    <div class="contact-info">
                        <div class="contact-item">📧 {{ email }}</div>
                        <div class="contact-item">📱 {{ telephone }}</div>
                        <div class="contact-item">📍 {{ adresse }}</div>
                    </div>
                </div>

                <div class="section">
                    <h2>Profil Professionnel</h2>
                    <p>{{ profil }}</p>
                </div>

                {% for section in sections %}
                <div class="section">
                    <h2>{{ section }}</h2>
                    {% if section == "Compétences techniques" or section == "Compétences" or section == "Compétences créatives" %}
                        <div class="skills">
                            {% for skill in competences %}
                            <span class="skill">{{ skill }}</span>
                            {% endfor %}
                        </div>
                    {% elif section == "Expérience" or section == "Expérience marketing" or section == "Expérience commerciale" or section == "Expérience RH" or section == "Expérience financière" %}
                        {% for exp in experiences %}
                        <div class="experience-item">
                            <h3>{{ exp.poste }}</h3>
                            <p class="date">{{ exp.entreprise }} - {{ exp.duree }}</p>
                            <p>{{ exp.description }}</p>
                        </div>
                        {% endfor %}
                    {% elif section == "Formation" %}
                        {% for formation in formations %}
                        <div class="education-item">
                            <h3>{{ formation.diplome }}</h3>
                            <p class="date">{{ formation.etablissement }} - {{ formation.annee }}</p>
                        </div>
                        {% endfor %}
                    {% else %}
                        <p>Contenu spécifique à {{ section }}...</p>
                    {% endif %}
                </div>
                {% endfor %}
            </div>
        </body>
        </html>
        """
        
        template = Template(html_template)
        return template.render(
            nom=infos_personnelles.get('nom', ''),
            titre_poste=infos_personnelles.get('titre_poste', poste),
            email=infos_personnelles.get('email', ''),
            telephone=infos_personnelles.get('telephone', ''),
            adresse=infos_personnelles.get('adresse', ''),
            profil=infos_personnelles.get('profil', f'Professionnel expérimenté dans le domaine de {poste.lower()}'),
            sections=template_data['sections'],
            competences=infos_personnelles.get('competences', []),
            experiences=infos_personnelles.get('experiences', []),
            formations=infos_personnelles.get('formations', [])
        )

def main():
    st.set_page_config(
        page_title="Générateur de CV Intelligent",
        page_icon="📄",
        layout="wide"
    )
    
    st.title("📄 Générateur de CV Intelligent")
    st.markdown("---")
    
    generator = CVGenerator()
    
    # Sidebar pour la sélection du poste
    st.sidebar.header("Configuration du CV")
    poste = st.sidebar.selectbox(
        "Choisissez le type de poste:",
        list(generator.templates.keys())
    )
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("### Sections du CV")
    template_info = generator.templates[poste]
    for section in template_info['sections']:
        st.sidebar.write(f"• {section}")
    
    # Formulaire principal
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.header("Informations Personnelles")
        
        # Informations de base
        nom = st.text_input("Nom complet", value="Jean Dupont")
        email = st.text_input("Email", value="jean.dupont@email.com")
        telephone = st.text_input("Téléphone", value="+33 6 12 34 56 78")
        adresse = st.text_area("Adresse", value="123 Rue de la Paix, 75001 Paris")
        
        # Profil professionnel
        st.header("Profil Professionnel")
        profil = st.text_area(
            "Décrivez votre profil professionnel",
            value=f"Professionnel expérimenté dans le domaine de {poste.lower()} avec une passion pour l'excellence et l'innovation.",
            height=100
        )
        
        # Compétences
        st.header("Compétences")
        competences_text = st.text_area(
            "Listez vos compétences (une par ligne)",
            value="\n".join([
                "Compétence 1",
                "Compétence 2", 
                "Compétence 3",
                "Compétence 4"
            ]),
            height=150
        )
        competences = [c.strip() for c in competences_text.split('\n') if c.strip()]
        
        # Expériences
        st.header("Expériences Professionnelles")
        nb_experiences = st.number_input("Nombre d'expériences", min_value=1, max_value=5, value=2)
        
        experiences = []
        for i in range(nb_experiences):
            with st.expander(f"Expérience {i+1}"):
                exp_poste = st.text_input(f"Poste {i+1}", key=f"exp_poste_{i}")
                exp_entreprise = st.text_input(f"Entreprise {i+1}", key=f"exp_entreprise_{i}")
                exp_duree = st.text_input(f"Durée {i+1}", value="2020-2023", key=f"exp_duree_{i}")
                exp_description = st.text_area(f"Description {i+1}", key=f"exp_description_{i}")
                
                if exp_poste and exp_entreprise:
                    experiences.append({
                        'poste': exp_poste,
                        'entreprise': exp_entreprise,
                        'duree': exp_duree,
                        'description': exp_description
                    })
        
        # Formations
        st.header("Formation")
        nb_formations = st.number_input("Nombre de formations", min_value=1, max_value=3, value=1)
        
        formations = []
        for i in range(nb_formations):
            with st.expander(f"Formation {i+1}"):
                form_diplome = st.text_input(f"Diplôme {i+1}", key=f"form_diplome_{i}")
                form_etablissement = st.text_input(f"Établissement {i+1}", key=f"form_etablissement_{i}")
                form_annee = st.text_input(f"Année {i+1}", value="2020", key=f"form_annee_{i}")
                
                if form_diplome and form_etablissement:
                    formations.append({
                        'diplome': form_diplome,
                        'etablissement': form_etablissement,
                        'annee': form_annee
                    })
    
    with col2:
        st.header("Aperçu du CV")
        
        # Bouton de génération
        if st.button("🔄 Générer le CV", type="primary"):
            infos_personnelles = {
                'nom': nom,
                'titre_poste': poste,
                'email': email,
                'telephone': telephone,
                'adresse': adresse,
                'profil': profil,
                'competences': competences,
                'experiences': experiences,
                'formations': formations
            }
            
            # Génération du CV
            cv_html = generator.generate_cv_template(poste, infos_personnelles)
            
            # Affichage du CV
            st.markdown("### Aperçu du CV généré:")
            st.components.v1.html(cv_html, height=600, scrolling=True)
            
            # Bouton de téléchargement
            st.markdown("---")
            st.markdown("### Télécharger le CV")
            
            # Conversion en PDF (simulation)
            b64 = base64.b64encode(cv_html.encode()).decode()
            href = f'<a href="data:text/html;base64,{b64}" download="cv_{nom}_{poste}.html">📥 Télécharger en HTML</a>'
            st.markdown(href, unsafe_allow_html=True)
            
            # Sauvegarde
            if st.button("💾 Sauvegarder"):
                with open(f"cv_{nom}_{poste}.html", "w", encoding="utf-8") as f:
                    f.write(cv_html)
                st.success("CV sauvegardé avec succès!")
    
    # Footer
    st.markdown("---")
    st.markdown(
        """
        <div style='text-align: center; color: #7f8c8d;'>
            <p>Générateur de CV Intelligent - Créé avec ❤️ et Streamlit</p>
        </div>
        """,
        unsafe_allow_html=True
    )

if __name__ == "__main__":
    main()