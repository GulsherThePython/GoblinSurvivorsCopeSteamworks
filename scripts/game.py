import pygame
from sys import exit
from scripts.sm import StateMachine
from scripts.settings import *
import asyncio
pygame.init()

class Game:
    def __init__(self, mode):
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Goblin Survivors")
        self.clock = pygame.time.Clock()
        self.mode = mode
        
        self.state_machine = StateMachine(self)

    
    async def run(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    exit()
                    pygame.quit()
                self.state_machine.handle_events(event)

            self.delta = self.clock.tick(60) / 1000

            self.state_machine.run()

            pygame.display.update()
            await asyncio.sleep(0)

