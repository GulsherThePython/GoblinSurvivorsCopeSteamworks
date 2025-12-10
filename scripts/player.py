import pygame
from os.path import join
from scripts.utills import resize_sprite
from scripts.settings import *
from scripts.healthbar import HealthBar

class Player:
    def __init__(self, game, x, y):
        self.game = game
        self.pos = pygame.Vector2(x, y)
        self.vel = pygame.Vector2()

        self.frames = [
            join("assets", "entities", "players", "1.png"),
            join("assets", "entities", "players", "2.png"),
            join("assets", "entities", "players", "3.png"),
            join("assets", "entities", "players", "4.png")
        ]

        self.current_frame_index = 0
        self.fps = ANIMATION_FPS

        self.img = resize_sprite(pygame.image.load(self.frames[self.current_frame_index]))
        self.rect = self.img.get_rect(center=(self.pos.x, self.pos.y))

        self.speed = 4
        self.hp = 100
        self.health = self.hp

        self.health_bar = HealthBar(self.game, self, self.health, self.hp)
    
    def handle_animations(self):
        if self.vel != pygame.Vector2(0, 0):
            self.current_frame_index += self.game.delta * self.fps
            if self.current_frame_index > len(self.frames):
                self.current_frame_index = 0
            self.img = resize_sprite(pygame.image.load(self.frames[int(self.current_frame_index)]).convert_alpha())
        else:
            self.img = resize_sprite(pygame.image.load(self.frames[0]).convert_alpha())
            self.current_frame_index = 1
    
    def handle_input(self):
        keys = pygame.key.get_pressed()

        self.vel = pygame.Vector2(0, 0)
                
        if keys[pygame.K_w]:
            self.vel.y = -1
        if keys[pygame.K_s]:
            self.vel.y = 1
        if keys[pygame.K_a]:
            self.vel.x = -1
        if keys[pygame.K_d]:
            self.vel.x = 1

    
    def handle_movement(self):
        if self.vel.length() != 0:
            self.vel = self.vel.normalize()

        self.rect.centery += self.vel.y * self.speed * TILE_SIZE * self.game.delta
        self.handle_collision_y()
        self.pos.y = self.rect.centery

        self.rect.centerx += self.vel.x * self.speed * TILE_SIZE * self.game.delta
        self.handle_collision_x()
        self.pos.x = self.rect.centerx

    
    def handle_collision_x(self):
        for sprite in self.game.state_machine.current_state.collision_sprites.items:
            if sprite.rect.colliderect(self.rect):
                if self.vel.x > 0:
                    self.rect.right = sprite.rect.left
                elif self.vel.x < 0:
                    self.rect.left = sprite.rect.right
    
    def handle_collision_y(self):
        for sprite in self.game.state_machine.current_state.collision_sprites.items:
            if sprite.rect.colliderect(self.rect):
                if self.vel.y > 0:
                    self.rect.bottom = sprite.rect.top
                elif self.vel.y < 0:
                    self.rect.top = sprite.rect.bottom
    
    def handle_death(self):
        if self.health <= 0:
            self.game.state_machine.swap_states(1)
                    

    
    def update(self):
        self.handle_death()
        self.handle_input()
        self.handle_movement()
        self.health_bar.health = self.health
        self.handle_animations()
