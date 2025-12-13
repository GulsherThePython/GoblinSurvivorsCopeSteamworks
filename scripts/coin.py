import pygame
from scripts.utills import resize_sprite

class Coin:
    def __init__(self, game, x, y, collector, value):
        self.game = game
        self.collector = collector
        self.value = value

        self.img = resize_sprite(pygame.surface.Surface((16, 16)), 4)
        self.img.fill((255, 255, 0))
        self.rect = self.img.get_rect(center=(x, y))
    
    def destroy(self):
        self.game.state_machine.current_state.coins.remove(self)
        self.game.state_machine.current_state.all_sprites.remove(self)
    
    def handle_collisions(self):
        if self.rect.colliderect(self.collector.rect):
            self.game.state_machine.current_state.score += self.value
            self.destroy()
            self.game.state_machine.current_state.enemy_spawn_time -= self.game.delta * self.game.state_machine.current_state.score
    
    def update(self):
        self.handle_collisions()