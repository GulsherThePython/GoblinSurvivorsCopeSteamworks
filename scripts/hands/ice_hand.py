from scripts.hands.hand import Hand
from scripts.fireball import Fireball

class IceHand(Hand):
    def __init__(self, game, owner):
        super().__init__(game, owner, projectile=Fireball)