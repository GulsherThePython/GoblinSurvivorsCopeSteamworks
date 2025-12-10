import pygame

class HealthBar:
    def __init__(self, game, owner, health, max_health):
        self.owner = owner
        self.game = game
        self.health = health
        self.max_health = max_health
        self.pos = pygame.Vector2()
        
        self.width = 100
        self.height = 10
        self.y_offset = -50


    def update(self):
        self.pos = pygame.Vector2(self.owner.rect.centerx, self.owner.rect.centery + self.y_offset)

    def render(self):
        offset = self.game.state_machine.current_state.camera.offset
        x = self.pos.x - offset.x
        y = self.pos.y - offset.y

        bg_rect = pygame.rect.Rect(x - self.width//2, y - self.height//2, self.width, self.height)
        pygame.draw.rect(self.game.screen, (100, 100, 100), bg_rect)

        health_ratio = self.health / self.max_health
        health_rect = pygame.rect.Rect(x - self.width//2, y - self.height//2, self.width * health_ratio, self.height)
        pygame.draw.rect(self.game.screen, (0, 255, 0), health_rect)



        