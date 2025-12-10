import pygame
from scripts.group import Group
from scripts.settings import *
from os.path import join
from scripts.utills import resize_sprite

class GameOver:
    def __init__(self, game, info):
        self.game = game
        self.score = info["score"]
        self.high_score = info["high_score"]
        self.font = pygame.font.Font(join("assets", "DotGothic16-Regular.ttf"), 16 * PIXEL_SIZE)

        self.title_surf = self.font.render("You Died", 0, (10, 10, 10))
        self.title_rect = self.title_surf.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 - 100))
        self.msg_surf = self.font.render("Click to restart", 0, (10, 10, 10))
        self.msg_rect = self.msg_surf.get_rect(center=(self.title_rect.centerx, self.title_rect.centery + 100))

        self.score_surf = self.font.render(f"Score: {self.score}", 0, (10, 10, 10))
        if self.score == self.high_score:
            self.high_score_surf = self.font.render(f"New High score: {self.high_score}", 0, (10, 50, 10))
        else:
            self.high_score_surf = self.font.render(f"High Score: {self.high_score}", 0, (50, 10, 10))
        
        self.restart_button_surf = resize_sprite(self.font.render("Reset High Score", 0, (200, 10, 10), (40, 20, 20)), 0.5)
        self.restart_button_rect = self.restart_button_surf.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT - 50))


    def handle_events(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.restart_button_rect.collidepoint(pygame.mouse.get_pos()):
                with open("high_score.txt", "w") as f:
                    f.write("0")
                self.high_score_surf = self.font.render(f"High Score: {0}", 0, (50, 10, 10))
                self.restart_button_surf = self.font.render("High Score Resetted", 0, (10, 10, 10))
            else:
                self.game.state_machine.swap_states(0)
    
    def cleanup(self):
        with open("high_score.txt", "r") as f:
            self.high_score = f.read()
        return {"score": self.score, "high_score": self.high_score}

    def run(self):
        self.game.screen.fill((100, 255, 100))
        self.game.screen.blit(self.title_surf, self.title_rect)
        self.game.screen.blit(self.msg_surf, self.msg_rect)
        self.game.screen.blit(self.score_surf, (100, 100))
        self.game.screen.blit(self.high_score_surf, (WINDOW_WIDTH - 600, 100))
        self.game.screen.blit(self.restart_button_surf, self.restart_button_rect)