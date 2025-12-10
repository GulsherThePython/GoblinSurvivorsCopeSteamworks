from scripts.enemies.enemy import Enemy
from os.path import join

class MeleeEnemy(Enemy):
    def __init__(self, game, x, y, target1, target2):
        super().__init__(game, [
            join("assets", "entities", "enemy", "goblins", "1.png"),
            join("assets", "entities", "enemy", "goblins", "2.png"),
            join("assets", "entities", "enemy", "goblins", "3.png"),
            join("assets", "entities", "enemy", "goblins", "4.png")
        ], x, y, target1, target2, health=10, coin_value=5, speed=1.5, damage=0)
        

        self.attack_time = 2
        self.attack_timer = self.attack_time
        self.can_attack_player = True
        self.is_attacking_player = False

        self.freeze_time = 1.5
        self.freeze_timer = self.freeze_time
        
        self.attack_damage = 40
    
    def handle_attack_timer(self):
        if not self.can_attack_player:
            self.attack_timer -= self.game.delta
            if self.attack_timer <= 0:
                self.can_attack_player = True
                self.attack_timer = self.attack_time
    
    def handle_attacking(self):
        if self.rect.colliderect(self.player.rect) and self.can_attack_player:
            self.can_attack_player = False
            self.attack_timer = self.attack_time
            self.player.health -= self.attack_damage

            self.is_attacking_player = True
            self.freeze_timer = self.freeze_time

    def handle_grace_period(self):
        if self.is_attacking_player:
            self.freeze_timer -= self.game.delta
            if self.freeze_timer <= 0:
                self.is_attacking_player = False
    
    def handle_movement(self):
        if not self.is_attacking_player:
            super().handle_movement()
    
    def update(self):
        self.handle_grace_period()
        self.handle_attack_timer()
        self.handle_attacking()
        super().update()
