# Algorithme de Dijkstra-Moore – Application interactive

## 1. Présentation du projet

Ce projet consiste à développer une application interactive permettant de comprendre et d'explorer l'algorithme de Dijkstra-Moore, utilisé pour déterminer le plus court chemin dans un graphe pondéré.

L'application a été développée avec Python et Streamlit. Elle permet aux utilisateurs de visualiser les graphes, de calculer les plus courts chemins et de suivre les différentes étapes d'exécution de l'algorithme.

## 2. Objectifs du projet

Les principaux objectifs de ce projet sont :

- Comprendre le fonctionnement de l'algorithme de Dijkstra-Moore.
- Visualiser graphiquement les graphes pondérés.
- Déterminer le plus court chemin entre deux sommets.
- Suivre les étapes de calcul de l'algorithme.
- Tester l'algorithme sur des graphes personnalisés.

## 3. Fonctionnalités de l'application

L'application propose plusieurs sections :

- **Accueil :** présentation générale du projet.
- **Théorie :** explication du principe et du fonctionnement de l'algorithme.
- **Biographie :** présentation de l'origine de l'algorithme et de son contexte historique.
- **Applications pratiques :** exemples d'utilisation de l'algorithme dans différents domaines.
- **Test interactif :** création et modification de graphes, calcul des plus courts chemins et visualisation des résultats.
- **À propos :** informations sur le projet et son équipe.

### Test interactif

L'utilisateur peut notamment :

- Créer son propre graphe orienté et pondéré.
- Modifier les sommets et les poids des arcs.
- Charger un exemple prédéfini.
- Choisir un sommet de départ et un sommet d'arrivée.
- Calculer le plus court chemin.
- Visualiser le chemin optimal sur le graphe.
- Consulter les distances et les chemins obtenus.
- Suivre les étapes d'exécution de l'algorithme.

> **Remarque :** l'algorithme de Dijkstra-Moore nécessite des poids d'arcs non négatifs.

## 4. Technologies utilisées

Le projet a été développé à l'aide des technologies suivantes :

| Technologie | Utilisation |
| :--- | :--- |
| **Python** | Langage de programmation principal |
| **Streamlit** | Création de l'interface interactive |
| **NetworkX** | Manipulation et traitement des graphes |
| **Matplotlib** | Visualisation graphique |
| **Pandas** | Manipulation des données |
| **NumPy** | Calculs numériques |
| **Streamlit Option Menu** | Navigation entre les différentes sections |

## 5. Structure du projet

```text
Projet-Dijkstra-Moore/
│
├── app.py
├── requirements.txt
├── README.md
│
├── images/
└── rapport.pdf
```

## 6. Installation et exécution

### Prérequis

- Python 3.9 ou une version ultérieure.
- Git (facultatif).

### Étape 1 : Cloner le dépôt

```bash
git clone https://github.com/NassiraHamiCh/Projet-Dijkstra-Moore.git
```

### Étape 2 : Accéder au dossier du projet

```bash
cd Projet-Dijkstra-Moore
```

### Étape 3 : Installer les dépendances

```bash
pip install -r requirements.txt
```

### Étape 4 : Lancer l'application

```bash
streamlit run app.py
```

Ou, si la commande `streamlit` n'est pas reconnue directement :

```bash
python -m streamlit run app.py
```

L'application sera accessible depuis votre navigateur à l'adresse :

```text
http://localhost:8501
```

## 7. Équipe et répartition du projet

Dans le cadre du module d'Optimisation, ce projet a été réalisé en collaboration entre deux équipes :

### Équipe Développement & Implémentation (Codage de l'application)

Ce dépôt correspond au travail réalisé par l'équipe chargée de la conception, du développement et du déploiement de l'application interactive :

- **Nassira Hamich**
- **Bah Thierno Souleymane**
- **El-hassani Massilia**
- **Kaous Soumia**

### Équipe Rédaction & Documentation (Rapport)

La rédaction du rapport théorique et analytique (`rapport.pdf`) a été assurée par une seconde équipe dédiée :

- **Mouna Grari**
- **Ihssane Elamini**
- **Ihsane Gueoual**
- **Fatima Zahra Elguerrabi**
- **Manal Akhrid**

## 8. Contexte académique

- **Établissement :** ENSAO (École Nationale des Sciences Appliquées d'Oujda)
- **Filière :** IDSCC (Ingénierie Data Sciences et Cloud Computing)
- **Module :** Optimisation Mathématique
- **Encadré par :** Pr. Abderrahim MBARKI
- **Année universitaire :** 2026–2027

## 9. Remerciements

Nous remercions notre professeur pour son accompagnement et ses explications, ainsi que l'équipe chargée du rapport pour sa collaboration. Nous espérons que cette application contribuera à faciliter la compréhension de l'algorithme de Dijkstra-Moore grâce à une approche interactive et visuelle.
