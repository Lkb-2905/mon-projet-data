# Dossier de Consultation des Entreprises (DCE) - Projet de Localisation IP

## 1. Contexte du Projet
Ce projet vise à fournir une solution logicielle complète permettant la géolocalisation d'adresses IP via une interface utilisateur moderne et intuitive. Le système se compose d'un serveur API backend et de deux clients (CLI et GUI/Web).

## 2. Besoins Fonctionnels
Le système doit répondre aux exigences suivantes :
*   **Géolocalisation IP** : Récupération précise des données de géolocalisation (Pays, Ville, Latitude, Longitude, Organisation) pour une adresse IP donnée.
*   **Interface Utilisateur** : Une interface graphique web accessible localement et à distance.
*   **Cartographie Interactive** : Visualisation des positions géographiques sur une carte interactive (Leaflet).
*   **Historique** : Conservation et affichage de l'historique des recherches de la session courante.
*   **Accessibilité Réseau** : Le service doit être accessible depuis n'importe quelle machine du réseau local.

## 3. Architecture Technique
Le projet repose sur une architecture client-serveur moderne utilisant Python :

### 3.1 Backend (`webserv.py`)
*   **Framework** : FastAPI
*   **Fonction** : Expose une API REST pour interroger un service de géolocalisation tiers.
*   **Port** : 8000
*   **Sécurité** : Gestion des erreurs HTTP et validation des entrées.

### 3.2 Frontend (`client_ui.py`)
*   **Framework** : NiceGUI (basé sur Vue.js/Quasar)
*   **Fonction** : Interface utilisateur riche et responsive.
*   **Port** : 8080
*   **Fonctionnalités Clés** :
    *   Saisie d'adresse IP.
    *   Affichage des résultats sous forme textuelle.
    *   Carte interactive OpenStreetMap intégrée.
    *   Liste d'historique dynamique.

### 3.3 Client Ligne de Commande (`client.py`)
*   **Fonction** : Outil simple pour tester l'API depuis un terminal.

## 4. Guide d'Installation

### 4.1 Prérequis
*   Python 3.10 ou supérieur
*   Poetry (Gestionnaire de dépendances)
*   Connexion Internet (pour l'API de géolocalisation et les tuiles de carte)

### 4.2 Installation
```bash
# Cloner le dépôt
git clone https://gitlab.esiea.fr/stanley.bryankemajounsaguet/mon-projet-data.git
cd mon-projet-data

# Installer les dépendances
poetry install
```

## 5. Guide d'Utilisation

### 5.1 Démarrage du Serveur API
```bash
poetry run uvicorn webserv:app --host 0.0.0.0 --port 8000 --reload
```
Le serveur sera accessible sur `http://localhost:8000` (et sur l'IP réseau).

### 5.2 Démarrage de l'Interface Utilisateur
```bash
poetry run python client_ui.py
```
L'interface sera accessible sur `http://localhost:8080` (et sur l'IP réseau).

### 5.3 Utilisation
1.  Ouvrir le navigateur à l'adresse indiquée.
2.  Saisir une adresse IP (ex: `8.8.8.8`) dans le champ de recherche.
3.  Cliquer sur **Localiser** ou appuyer sur *Entrée*.
4.  Consulter les détails dans l'historique et voir le marqueur sur la carte.

## 6. Maintenance et Évolutions
Le code est structuré pour être facilement maintenable. Les fichiers sources sont situés à la racine du projet `mon-projet-data`.
*   **Améliorations futures possibles** : Persistance de l'historique (base de données), authentification utilisateur, support HTTPS.

---
**Contact Technique** : KAMENI TCHOUATCHEU GAETAN BRUNEL
