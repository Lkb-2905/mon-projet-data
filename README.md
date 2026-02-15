# 🌍 Projet de Localisation IP

![Python](https://img.shields.io/badge/python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)
![NiceGUI](https://img.shields.io/badge/NiceGUI-Success?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Operational-brightgreen?style=for-the-badge)

> **Une solution complète et moderne pour la géolocalisation d'adresses IP en temps réel.**

---

## 📸 Aperçu

![Interface Utilisateur](screenshot.png)
*(Veuillez déposer votre capture d'écran ici sous le nom `screenshot.png`)*

---

## ⚡ Démarrage Rapide

Suivez ces instructions précises pour lancer le projet en moins de 2 minutes.

### 1. Prérequis
Assurez-vous d'avoir installé :
*   **Python 3.10+**
*   **Poetry** (Gestionnaire de dépendances)

### 2. Installation
Ouvrez votre terminal (PowerShell ou CMD) et exécutez :

```powershell
# 1. Entrez dans le dossier du projet
cd mon-projet-data

# 2. Installez les dépendances
poetry install
```

### 3. Exécution
⚠️ **IMPORTANT : Vous devez ouvrir DEUX terminaux séparés.**

#### Terminal 1 : Le Serveur (Backend)
Lance API qui communique avec le service de géolocalisation.
```powershell
cd mon-projet-data
poetry run uvicorn webserv:app --host 127.0.0.1 --port 8000 --reload
```

#### Terminal 2 : L'Interface (Frontend)
Lance l'interface graphique dans votre navigateur.
```powershell
cd mon-projet-data
poetry run python client_ui.py
```
👉 L'application s'ouvrira automatiquement sur : `http://localhost:8080`

---

## 🏗️ Architecture

Ce projet repose sur une architecture client-serveur robuste :

| Composant | Technologie | Description |
| :--- | :--- | :--- |
| **Backend** | **FastAPI** | API REST performante gérant la logique métier et les appels externes. |
| **Frontend** | **NiceGUI** | Interface web réactive, incluant une carte interactive (Leaflet) et un historique. |
| **Client CMD** | **Python** | Outil ligne de commande pour des tests rapides via le terminal. |

---

## 🛠️ Dépannage

### ❌ Erreur : `WinError 10061` (Connexion refusée)
*   **Cause** : Le client essaie de se connecter au serveur, mais celui-ci n'est pas allumé.
*   **Solution** : Assurez-vous que le **Terminal 1** (Serveur) est bien lancé et ne contient pas d'erreurs **AVANT** de lancer le Terminal 2.

### ❌ Erreur : `Poetry could not find a pyproject.toml`
*   **Cause** : Vous êtes dans le mauvais dossier.
*   **Solution** : Tapez `cd mon-projet-data` pour entrer dans le sous-dossier contenant les fichiers du projet.

---

## 👤 Auteurs
**Contact Technique** : KAMENI TCHOUATCHEU GAETAN BRUNEL
