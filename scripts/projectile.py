import pygame
from scripts.utills import resize_sprite
from scripts.settings import *
from os.path import join

class Projectile:
    def __init__(self, game, img_path, x, y, direction, speed, lifetime, damage):
        self.game = game
        self.direction = direction

        self.pos = pygame.Vector2(x, y)

        self.img = resize_sprite(pygame.image.load(img_path))
        self.rect = self.img.get_rect(center=self.pos)

        self.lifetime = lifetime
        self.lifetimer = self.lifetime
        self.speed = speed

        self.damage = damage
    
    def handle_movement(self):
        self.pos += self.direction * self.speed * self.game.delta * TILE_SIZE
        self.rect.center = self.pos

    def handle_time(self):
        if self.lifetimer <= 0:
            self.destroy()
        else:
            self.lifetimer -= self.game.delta

    def destroy(self):
        if self in self.game.state_machine.current_state.all_sprites.items:
            self.game.state_machine.current_state.all_sprites.remove(self)
            self.game.state_machine.current_state.projectiles.remove(self)
        else:
            pass

    def update(self):
        self.handle_time()
        self.handle_movement()