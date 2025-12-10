import pygame
from pytmx.util_pygame import load_pygame
from scripts.utills import Object, resize_sprite
from scripts.group import Group
from scripts.settings import *

class World:
    def __init__(self, game, tilemap_path, state):
        self.game = game
        self.map = load_pygame(tilemap_path)
        self.tiles = Group(self.game)
        self.objects = Group(self.game)
        self.state = state
        self.rock = None

        self.setup()
    
    def setup(self):
        for x, y, img in self.map.get_layer_by_name("Ground").tiles():
            self.tiles.add(Object(resize_sprite(img), x * TILE_SIZE, y * TILE_SIZE))
        
        for obj in self.map.get_layer_by_name("Objects"):
            if obj.properties.get("collidable", False):
                _object = Object(resize_sprite(obj.image), obj.x * PIXEL_SIZE, obj.y * PIXEL_SIZE)
                self.state.collision_sprites.add(_object)
                if obj.name == "rock":
                    self.rock = _object
            elif obj.type == "spawn":
                if obj.name == "player_spawn":
                    self.state.player_pos = obj.x * PIXEL_SIZE, obj.y * PIXEL_SIZE
                if obj.name == "enemy_spawn":
                    self.state.enemy_spawn_positions.append((obj.x * PIXEL_SIZE, obj.y * PIXEL_SIZE))

    def render(self):
        self.tiles.render()