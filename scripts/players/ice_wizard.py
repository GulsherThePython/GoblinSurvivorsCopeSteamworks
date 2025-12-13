from scripts.players.player import Player
from scripts.hands.ice_hand import IceHand
from os.path import join

class IceWizard(Player):
    def __init__(self, game, x, y, hp, speed, frames):
        super().__init__(game, x, y, hp, speed=4,
            frames=[
            join("assets", "entities", "players", "1.png"), 
            join("assets", "entities", "players", "2.png"),
            join("assets", "entities", "players", "3.png"),
            join("assets", "entities", "players", "4.png")
        ], hand=IceHand)
        
        self.splash_radius = 0