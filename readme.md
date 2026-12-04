# 🚗 Jeu de Prédiction de Consommation : Joueur vs IA 🤖

Ce projet est un mini-jeu en ligne de commande où vous affrontez une Intelligence Artificielle pour deviner la consommation de carburant (en L/100km) de différentes voitures à partir de leurs caractéristiques techniques (poids, puissance, nombre de cylindres). ⛽

## 🚀 Comment lancer le jeu

### 1. Prérequis 📋
Assurez-vous d'avoir **Python 3** installé sur votre ordinateur, ainsi que le fichier de données `cars.csv` placé dans le même dossier que `game.py`. 📁

### 2. Installation des dépendances 📦
Ouvrez votre terminal dans le dossier du projet et installez les bibliothèques nécessaires (`pandas` et `scikit-learn`) avec la commande :
`pip install pandas scikit-learn`

### 3. Lancement 🎮
Exécutez le script principal avec la commande suivante :
`python game.py`

Suivez ensuite les instructions affichées à l'écran pour entrer vos estimations au fil des 5 manches ! 🏆

## 🧠 Ce que j'ai compris de ce qu'est une IA

1. **📊 L'apprentissage à partir de données :** Une IA ne devine pas au hasard ; elle s'entraîne sur un historique d'exemples concrets (ici, une partie des données du fichier `cars.csv`) pour repérer des logiques mathématiques.
2. **🔍 La recherche de corrélations :** Grâce à un algorithme (ici la régression linéaire), elle calcule l'influence de chaque critère (poids, puissance, cylindres) sur le résultat final (la consommation).
3. **🎯 La généralisation :** Une fois entraînée, l'IA est capable d'appliquer ce modèle mathématique à de nouvelles situations qu'elle n'a jamais rencontrées auparavant (les données de test).
4. **📏 L'évaluation par l'erreur :** La performance d'une IA se mesure en comparant ses prédictions à la réalité pour évaluer sa marge d'erreur.
5. **🧮 Un outil statistique, pas magique :** Une IA n'a pas de conscience ou de compréhension du monde ; c'est un programme informatique qui optimise des calculs probabilistes et statistiques pour faire la meilleure estimation possible.