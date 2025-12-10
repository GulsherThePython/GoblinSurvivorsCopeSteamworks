import pygame
from scripts.utills import resize_sprite
from scripts.projectile import Projectile
from math import atan2, pi
from os.path import join

class Dart(Projectile):
    def __init__(self, game, img_path, x, y, direction):
        super().__init__(game, img_path, x, y, direction, speed=5, lifetime=2, damage=25)
        self.og_img = resize_sprite(pygame.image.load(join("assets", "spear.png")).convert_alpha())
    
    def handle_collision(self):
        player = self.game.state_machine.current_state.player
        if self.rect.colliderect(player.rect):
            self.destroy()
            player.health -= self.damage
    
        for sprite in self.game.state_machine.current_state.projectiles.items:
            if sprite is self:
                continue
            if self.rect.colliderect(sprite.rect):
                self.destroy()
                sprite.destroy()
        
    def update(self):
        super().update()
        self.handle_collision()
        angle = -atan2(self.direction.y, self.direction.x) * 180 / pi
        self.img = pygame.transform.rotate(self.og_img, angle)
        self.rect = self.img.get_rect(center=self.rect.center)
