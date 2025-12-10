import pygame 
from scripts.utills import resize_sprite 
from scripts.settings import * 
from scripts.healthbar import HealthBar 
from scripts.coin import Coin

class Enemy:
    def __init__(self, game, frames, x, y, target1, target2, health, coin_value, speed, damage):
        self.game = game
        self.direction = pygame.Vector2()
        self.pos = pygame.Vector2(x, y)
        self.speed = speed

        self.frames = frames
        self.frame_index = 0
        self.fps = ANIMATION_FPS

        self.img = resize_sprite(pygame.image.load(self.frames[self.frame_index]))
        self.rect = self.img.get_rect(center=(self.pos.x, self.pos.y))

        self.player_sight_radius = 20
        #! -------- DEBUG ONLY -----------
        self.player_visible_hitbox = pygame.surface.Surface(
            (self.player_sight_radius / 2 * TILE_SIZE, self.player_sight_radius / 2 * TILE_SIZE),
            pygame.SRCALPHA
        )
        self.player_visible_hitbox.fill((255, 255, 255, 50))
        #!--------------------------------
        self.player_hitbox = self.player_visible_hitbox.get_rect(center=self.pos)

        self.rock = target1
        self.player = target2
        self.target = self.rock

        self.hp = health
        self.health = self.hp
        self.health_bar = HealthBar(self.game, self, self.health, self.hp)

        self.damage = damage
        self.coin_value = coin_value
    
    def handle_animations(self):
        if self.direction != pygame.Vector2(0, 0):
            self.frame_index += self.game.delta * self.fps
            if self.frame_index > len(self.frames):
                self.frame_index = 0
            self.img = resize_sprite(pygame.image.load(self.frames[int(self.frame_index)]).convert_alpha())
        else:
            self.img = resize_sprite(pygame.image.load(self.frames[0]).convert_alpha())
            self.frame_index = 1
        

    def can_see_player(self) -> bool:
        return self.player.rect.colliderect(self.player_hitbox)

    def handle_movement(self):
        self.direction = self.target.pos - self.pos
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

    def find_target(self):
        if self.can_see_player():
            self.target = self.player
        else:
            self.target = self.rock

    def handle_collision_x(self):
        for sprite in self.game.state_machine.current_state.collision_sprites.items:
            if sprite == self.rock:
                continue
            if sprite.rect.colliderect(self.rect):
                if self.direction.x > 0:
                    self.rect.right = sprite.rect.left
                elif self.direction.x < 0:
                    self.rect.left = sprite.rect.right

    def handle_collision_y(self):
        for sprite in self.game.state_machine.current_state.collision_sprites.items:
            if sprite == self.rock:
                continue
            if sprite.rect.colliderect(self.rect):
                if self.direction.y > 0:
                    self.rect.bottom = sprite.rect.top
                elif self.direction.y < 0:
                    self.rect.top = sprite.rect.bottom

    def destroy(self):
        state = self.game.state_machine.current_state
        state.enemies.remove(self)
        state.all_sprites.remove(self)

        coin = Coin(self.game, self.rect.centerx, self.rect.centery, self.player, self.coin_value)
        state.coins.add(coin)
        state.all_sprites.add(coin)

    def handle_win_condition(self):
        if self.rect.colliderect(self.rock.rect):
            self.game.state_machine.swap_states(1)
        if self.rect.colliderect(self.player.rect):
            self.player.health -= self.damage * self.game.delta

    def handle_death(self):
        if self.health <= 0:
            self.destroy()

    def update(self):
        self.handle_win_condition()

        if self.game.mode.lower() == "debug":
            self.game.screen.blit(
                self.player_visible_hitbox,
                self.player_hitbox.topleft - self.game.state_machine.current_state.camera.offset
            )

        self.find_target()
        self.handle_movement()
        self.health_bar.health = self.health
        self.handle_death()
        self.handle_animations()
