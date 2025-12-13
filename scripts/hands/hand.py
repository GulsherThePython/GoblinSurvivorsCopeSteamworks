import pygame
from os.path import join
from math import atan2, pi
from scripts.settings import *
from scripts.utills import resize_sprite

class Hand:
    def __init__(self, game, owner, projectile):
        self.game = game

        self.direction = pygame.Vector2()
        self.angle = 0
        self.mouse_pos = ()
        self.screen_coordinates = ()
        
        self.owner = owner
        self.is_shooting = False

        self.img = pygame.surface.Surface((0, 0))
        self.rect = self.owner.rect

        self.can_shoot = False
        self.shot_delay = 0.5
        self.shot_timer = self.shot_delay

        self.damage = 4
        self.damage_increment = 5

        self.line_length = 6000

        self.projectile = projectile

        

    def handle_shooting(self):
        if self.is_shooting:
            fireball = self.projectile(self.game, join("assets", "fireball.png"), self.rect.centerx, self.rect.centery, self.direction, 5, 2, round(self.damage))
            self.game.state_machine.current_state.all_sprites.add(fireball)
            self.game.state_machine.current_state.projectiles.add(fireball)
            self.is_shooting = False
            self.damage = 1
    
    def handle_events(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and self.can_shoot:
            self.is_shooting = True
            self.can_shoot = False
    
    def handle_shot_timer(self):
        if not self.can_shoot:
            if self.shot_timer <= 0:
                self.can_shoot = True
                self.shot_timer = self.shot_delay
            else:
                self.shot_timer -= self.game.delta
    
    def handle_bonus_damage(self):
        if self.can_shoot:
            self.damage += self.damage_increment * self.game.delta

    def get_vars(self):
        self.screen_coordinates = (self.rect.centerx - self.game.state_machine.current_state.camera.offset.x, self.rect.centery - self.game.state_machine.current_state.camera.offset.y)
        self.mouse_pos = pygame.mouse.get_pos()
        self.direction = pygame.Vector2(self.mouse_pos[0] - self.screen_coordinates[0], self.mouse_pos[1] - self.screen_coordinates[1])
        if self.direction.length() != 0:
            self.direction = self.direction.normalize()
        self.angle = -(atan2(self.direction.y, self.direction.x) * (180/pi))
    
    def make_line(self):
        camera = self.game.state_machine.current_state.camera

        start = pygame.Vector2(self.rect.centerx, self.rect.centery)
        end = start + self.direction * self.line_length

        start_screen = pygame.Vector2(start.x - camera.offset.x, start.y - camera.offset.y)
        end_screen = pygame.Vector2(end.x - camera.offset.x, end.y - camera.offset.y)

        dot_spacing = 20
        dot_length = 10

        line_vec = end_screen - start_screen
        line_len = line_vec.length()
        if line_len == 0:
            return

        line_dir = line_vec.normalize()

        current_length = 0
        while current_length < line_len:
            dot_start = start_screen + line_dir * current_length
            dot_end = dot_start + line_dir * dot_length
            pygame.draw.line(self.game.screen, (10, 10, 10), dot_start, dot_end, 3)
            current_length += dot_spacing



    
    def update(self):
        self.get_vars()
        self.handle_shooting()
        self.handle_shot_timer()
        self.handle_bonus_damage()
        self.rect = self.owner.rect
        self.make_line()