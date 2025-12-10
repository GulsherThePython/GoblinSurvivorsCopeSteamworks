import pygame
from scripts.settings import *

class Camera:
    def __init__(self, game, target, speed = 5.0):
        self.game = game
        self.target = target
        self.offset = pygame.Vector2()
        self.speed = speed

    def update(self):
        target_x = self.target.rect.centerx - WINDOW_WIDTH / 2
        target_y = self.target.rect.centery - WINDOW_HEIGHT / 2

        self.offset.x += (target_x - self.offset.x) * self.speed * self.game.delta
        self.offset.y += (target_y - self.offset.y) * self.speed * self.game.delta
