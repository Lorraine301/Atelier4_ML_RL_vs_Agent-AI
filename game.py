import pygame, sys, random


class Game:

    def __init__(self, agent1, mode="RL_AI"):
        pygame.init()
        self.clock = pygame.time.Clock()
        self.agent1 = agent1
        self.mode = mode

        # screen settings
        self.screen_width = 1280
        self.screen_height = 820
        self.screen = pygame.display.set_mode((self.screen_width, self.screen_height))
        pygame.display.set_caption("Pong")

        # game objects
        self.ball = pygame.Rect(self.screen_width / 2 - 15,
                                self.screen_height / 2 - 15, 30, 30)
        self.player = pygame.Rect(self.screen_width - 10,
                                  self.screen_height / 2 - 70, 10, 140)
        self.opponent = pygame.Rect(10,
                                    self.screen_height / 2 - 70, 10, 140)

        self.bg_color = pygame.Color("grey12")
        self.light_grey = (200, 200, 200)

        self.ball_speed_x = 7 * random.choice((1, -1))
        self.ball_speed_y = 7 * random.choice((1, -1))
        self.player_speed = 0
        self.opponent_speed = 7

        # text variables
        self.player_score = 0
        self.opponent_score = 0

        self.game_font = pygame.font.Font("freesansbold.ttf", 32)

    def ball_animation(self):
        self.ball.x += self.ball_speed_x
        self.ball.y += self.ball_speed_y

        if self.ball.top <= 0 or self.ball.bottom >= self.screen_height:
            self.ball_speed_y *= -1

        if self.ball.left <= 0 or self.ball.right >= self.screen_width:
            if self.ball.left <= 0:
                self.player_score += 1
            if self.ball.right >= self.screen_width:
                self.opponent_score += 1
            self.ball_restart()

        # Collision
        if self.ball.colliderect(self.player) or self.ball.colliderect(self.opponent):
            self.ball_speed_x *= -1

    def player_animation(self):
        self.player.y += self.player_speed
        if self.player.top <= 0:
            self.player.top = 0
        if self.player.bottom >= self.screen_height:
            self.player.bottom = self.screen_height
    
    def opponent_animation(self):
        # Empêche la raquette de sortir de l'écran
        if self.opponent.top <= 0:
            self.opponent.top = 0
        if self.opponent.bottom >= self.screen_height:
            self.opponent.bottom = self.screen_height
    
    def opponent_ai(self):
        # Adversaire suit la balle avec vitesse fixe
        if self.opponent.centery < self.ball.centery:
           self.opponent.y += 7
        elif self.opponent.centery > self.ball.centery:
           self.opponent.y -= 7
        # Empêcher la raquette de sortir de l'écran
        if self.opponent.top < 0:
          self.opponent.top = 0
        if self.opponent.bottom > self.screen_height:
          self.opponent.bottom = self.screen_height


    def ball_restart(self):
        self.ball.center = (self.screen_width / 2, self.screen_height / 2)
        self.ball_speed_y *= random.choice((1, -1))
        self.ball_speed_y *= random.choice((1, -1))
    
    # Boucle de jeu classique 
    def play(self, training=True, steps=2000, render=False):
        rewards = []
        state = self.getStateKey()

        for _ in range(steps):

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return rewards

            # === ACTION ===
            action = self.agent1.get_action(state)
            self.move(action)

            # === DYNAMIQUE ===
            self.ball_animation()
            self.player_animation()
            self.opponent_ai()

            # === REWARD ===
            reward = 0

            if self.ball.colliderect(self.player):
                reward = 0.1

            if self.player_score > 0:
                reward = 1
                self.player_score = 0

            if self.opponent_score > 0:
                reward = -1
                self.opponent_score = 0


            next_state = self.getStateKey()

            if training:
                self.agent1.update(state, next_state, action, None, reward)

            rewards.append(reward)
            state = next_state

            # === RENDER ===
            if render:
                self.screen.fill(self.bg_color)
                pygame.draw.rect(self.screen, self.light_grey, self.player)
                pygame.draw.rect(self.screen, self.light_grey, self.opponent)
                pygame.draw.ellipse(self.screen, self.light_grey, self.ball)
                pygame.display.flip()
                self.clock.tick(60)
        return rewards
    
    # Définition de l’état (discrétisation)
    def getStateKey(self):
        ball_x = int(self.ball.x / 50)
        ball_y = int(self.ball.y / 50)
        ball_vx = 1 if self.ball_speed_x > 0 else -1
        ball_vy = 1 if self.ball_speed_y > 0 else -1
        player_y = int(self.player.y / 50)
        return (ball_x, ball_y, ball_vx, ball_vy, player_y)

    # Application d’une action RL
    def move(self, action):
        if action == -1:
            self.player_speed = -6
        elif action == 1:
            self.player_speed = 6
        else:
            self.player_speed = 0
  