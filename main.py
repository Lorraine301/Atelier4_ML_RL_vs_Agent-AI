import game as g
import pygame
import agent as ag
import matplotlib.pylab as plt
import numpy as np



class GameLearning:

    def __init__(self, alpha=0.7, gamma=0.95, epsilon=0.1):
        
        # Après pour un agent RL contre un IA classique
        self.agent1 = ag.Qlearning(alpha, gamma, epsilon,  eps_decay = 1e-5)
        self.game = g.Game(self.agent1, mode="RL_AI")
        self.games_played = 0

    # Modification de la méthode beginPlaying() pour la graphe des récompenses
    def beginPlaying(self, episodes):

        episode_rewards = []

        for ep in range(episodes):
            rewards = self.game.play(training=True, steps=2000, render=False)
            episode_rewards.append(sum(rewards))
        
        return episode_rewards    

if __name__ == '__main__':
    pygame.init()
    gl = GameLearning()    
    rewards = gl.beginPlaying(2000)

    print("...Test de l'agent entraîné...")
    gl.game.play(training=False, steps=2000, render=True)

    pygame.quit()  # fermer pygame APRES le test

    # Tracer la courbe des récompenses
    plt.figure(figsize=(10, 5))

    # Reward par épisode
    plt.plot(rewards, label="Episode Reward", alpha=0.4)

    # Moyenne glissante
    window = 50
    moving_avg = np.convolve(
        rewards,
        np.ones(window) / window,
        mode='valid'
    )
    plt.plot(
        range(window - 1, len(rewards)),
        moving_avg,
        label=f"Moving Average ({window})",
        linewidth=2
    )

    plt.xlabel("Episodes")
    plt.ylabel("Total Reward per Episode")
    plt.title("Learning Curve of the RL Agent")
    plt.legend()
    plt.grid(True)
    plt.show()
