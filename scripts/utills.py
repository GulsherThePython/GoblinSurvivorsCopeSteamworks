import pygame
from scripts.settings import *

def resize_sprite(image: pygame.surface.Surface, factor = PIXEL_SIZE):
    return pygame.transform.scale(image, (image.get_width() * factor, image.get_height() * factor))

class Object:
    def __init__(self, image, x, y):
        self.img = image
        self.rect = self.img.get_rect(topleft=(x, y))
        self.pos = pygame.Vector2(x, y)
    
    def update(self):
        self.rect.center = self.pos
