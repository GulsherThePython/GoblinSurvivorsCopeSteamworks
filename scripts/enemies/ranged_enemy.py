import pygame
from scripts.enemies.enemy import Enemy
from scripts.dart import Dart
from scripts.settings import *
from os.path import join

class RangedEnemy(Enemy):
    def __init__(self, game, x, y, target1, target2):
        super().__init__(game, [
            join("assets", "entities", "enemy", "spear_goblins", "1.png"),
            join("assets", "entities", "enemy", "spear_goblins", "2.png"),
            join("assets", "entities", "enemy", "spear_goblins", "3.png"),
            join("assets", "entities", "enemy", "spear_goblins", "4.png")
        ], x, y, target1, target2, health=10, coin_value=1, speed=1, damage=50)

        self.player_range_radius = 10

        self.shoot_delay = 3
        self.shoot_timer = 0

        self.player_range_hitbox = pygame.rect.Rect(self.rect.centerx, self.rect.centery, self.player_range_radius/2 * TILE_SIZE, self.player_range_radius/2 * TILE_SIZE)
        
    
    def handle_movement(self):
        self.direction = 1.0 * self.target.pos - self.pos
        if self.direction.length() != 0:
            self.direction = self.direction.normalize()
        
        speed = self.speed * TILE_SIZE * self.game.delta
        self.rect.centerx += self.direction.x * speed
        self.handle_collision_x()
        self.pos.x = self.rect.centerx

        self.rect.centery += self.direction.y * speed
        self.handle_collision_y()
        self.pos.y = self.rect.centery

        self.player_hitbox.center = self.pos
        self.player_range_hitbox.center = self.pos
    
    def handle_shooting(self):
        if self.shoot_timer <= 0:
            direction = pygame.Vector2(
                self.player.rect.centerx - self.rect.centerx,
                self.player.rect.centery - self.rect.centery
            )
            if direction.length() != 0:
                direction = direction.normalize()
            
            dart = Dart(self.game, join("assets", "fireball.png"), self.rect.centerx, self.rect.centery, direction)
            self.game.state_machine.current_state.all_sprites.add(dart)
            self.game.state_machine.current_state.projectiles.add(dart)

            self.shoot_timer = self.shoot_delay
        else:
            self.shoot_timer -= self.game.delta

    
    def in_range(self) -> bool:
        if self.player.rect.colliderect(self.player_range_hitbox):
            return True
        return False

    def update(self):
        self.handle_win_condition()
        if self.game.mode.lower() == "debug":
            self.game.screen.blit(self.player_visible_hitbox, self.player_hitbox.topleft - self.game.state_machine.current_state.camera.offset)

        self.find_target()
        if not self.in_range():
            self.handle_movement()
        else:
            self.handle_shooting()
        self.health_bar.health = self.health
        self.handle_death()
        self.handle_animations()