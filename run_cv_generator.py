#!/usr/bin/env python3
"""
Script de lancement pour le générateur de CV
"""

import subprocess
import sys
import os

def install_requirements():
    """Installe les dépendances nécessaires"""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dépendances installées avec succès!")
    except subprocess.CalledProcessError as e:
        print(f"❌ Erreur lors de l'installation des dépendances: {e}")
        return False
    return True

def run_app():
    """Lance l'application Streamlit"""
    try:
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", "cv_generator.py",
            "--server.port", "8501",
            "--server.address", "0.0.0.0"
        ])
    except KeyboardInterrupt:
        print("\n👋 Application arrêtée par l'utilisateur")
    except Exception as e:
        print(f"❌ Erreur lors du lancement de l'application: {e}")

if __name__ == "__main__":
    print("🚀 Lancement du Générateur de CV Intelligent...")
    
    # Vérifier si les dépendances sont installées
    if not os.path.exists("requirements.txt"):
        print("❌ Fichier requirements.txt non trouvé!")
        sys.exit(1)
    
    # Installer les dépendances
    if install_requirements():
        print("🌐 Lancement de l'application web...")
        print("📱 L'application sera accessible sur: http://localhost:8501")
        print("⏹️  Appuyez sur Ctrl+C pour arrêter l'application")
        run_app()
    else:
        print("❌ Impossible de lancer l'application")
        sys.exit(1)