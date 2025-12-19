# Pong — Agent RL vs Agent IA

## Description
Dans ce mode, un agent basé sur l’algorithme de Q-learning contrôle la raquette du joueur
(face droite) et joue contre une intelligence artificielle classique.
L’agent apprend à partir des récompenses reçues en interaction avec l’environnement.

## Fichiers
- `agent.py` : implémentation de l’algorithme Q-learning (ε-greedy).
- `game.py` : logique du jeu Pong et intégration de l’agent RL.
- `main.py` : entraînement de l’agent et affichage du graphe des récompenses.

## Récompenses
- +1 : le joueur RL marque un point
- -1 : l’IA adverse marque un point
- +0.1 : le joueur RL touche la balle
- 0 : sinon

## Exécution
```bash
python main.py

