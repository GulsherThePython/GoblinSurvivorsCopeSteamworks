import pygame
from scripts.player import Player, join
from scripts.group import Group
from scripts.camera import Camera
from scripts.world import World
from scripts.enemies.melee_enemy import MeleeEnemy
from scripts.enemies.ranged_enemy import RangedEnemy
from scripts.utills import resize_sprite
from scripts.hand import Hand
from random import choice
from scripts.settings import *

class GameActive:
    def __init__(self, game):
        pygame.init()
        pygame.mixer.init()
        self.game = game
        self.all_sprites = Group(self.game)

        self.score = 0
        self.high_score = int(self.load_high_score())
        self.font = pygame.font.Font(join("assets", "DotGothic16-Regular.ttf"), 16 * PIXEL_SIZE)

        self.player_pos = (0, 0)
        self.enemy_spawn_positions = []
        self.enemies = Group(self.game)
        
        self.enemy_spawn_time = 5
        self.enemy_spawn_timer = self.enemy_spawn_time

        self.collision_sprites = Group(self.game)

        self.world = World(self.game, join("assets", "tilemaps", "world.tmx"), self)

        self.player = Player(self.game, self.player_pos[0], self.player_pos[1])
        self.rock = self.world.rock
        self.hand = Hand(self.game, self.player)

        self.camera = Camera(self.game, self.player)

        self.projectiles = Group(self.game)

        self.coins = Group(self.game)

        self.all_sprites.add(self.world)
        self.all_sprites.add(self.player)
        self.all_sprites.add(self.collision_sprites)
        self.all_sprites.add(self.enemies)
        self.all_sprites.add(self.projectiles)
        self.all_sprites.add(self.coins)
        self.all_sprites.add(self.hand)

        self.background_music = pygame.mixer.Sound(join("assets", "main_music.mp3"))
        self.background_music.set_volume(0.5)
        self.background_music.play(loops=-1)

    
    def handle_spawn_enemies(self):
        self.enemy_spawn_timer -= self.game.delta
        if self.enemy_spawn_timer <= 0:
            self.enemy_spawn_timer = self.enemy_spawn_time
            spawn = choice(self.enemy_spawn_positions)
            enemy = choice([
                RangedEnemy(self.game, spawn[0], spawn[1], self.rock, self.player),
                MeleeEnemy(self.game, spawn[0], spawn[1], self.rock, self.player)
            ])
            self.enemies.add(enemy)
            self.all_sprites.add(enemy)
        self.enemy_spawn_time -= self.game.delta * self.score
        if self.enemy_spawn_time >= 0:
            self.enemy_spawn_time = 0
    
    def handle_events(self, event):
        for item in self.all_sprites.items:
            if type(item) == Group:
                for item2 in item.items:
                    if hasattr(item2, "handle_events"):
                        item2.handle_events(event)
            else:
                if hasattr(item, "handle_events"):
                    item.handle_events(event)
    
    
    def load_high_score(self):
        with open("high_score.txt", "r") as f:
            return f.read()

    def cleanup(self):
        self.all_sprites.empty()
        # pygame.mixer.stop()
        if round(self.score) > self.high_score:
            with open("high_score.txt", "w") as f:
                f.write(str(round(self.score)))
        return {"score": round(self.score), "high_score": self.high_score}
    
    def render_hud(self):
        self.score_surface = self.font.render(str(round(self.score)), 0, (10, 10, 10))
        self.score_rect = self.score_surface.get_rect(center=(100, 100))

        self.high_score_surface = self.font.render(str(self.high_score), 0, (10, 10, 10))
        self.high_score_rect = self.score_surface.get_rect(center=(WINDOW_WIDTH - 100, 100))

        self.hand_damage = self.hand.damage
        self.hand_damage_surface = resize_sprite(self.font.render(f"Damage: {round(self.hand_damage)}", 0, (self.hand_damage + 10, 10, 10)), 0.5)
        self.game.screen.blit(self.hand_damage_surface, self.hand_damage_surface.get_rect(center=(WINDOW_WIDTH // 2, 50)))
        
        self.game.screen.blit(self.score_surface, self.score_rect)
        self.game.screen.blit(self.high_score_surface, self.high_score_rect)

        

    
    def run(self):
        self.handle_spawn_enemies()
        self.camera.update()
        self.all_sprites.render()
        self.all_sprites.update()
        self.render_hud()
        
