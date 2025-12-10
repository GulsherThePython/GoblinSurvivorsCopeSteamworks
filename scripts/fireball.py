from scripts.projectile import Projectile

class Fireball(Projectile):
    def __init__(self, game, img_path, x, y, direction, speed, lifetime, damage):
        super().__init__(game, img_path, x, y, direction, speed=5, lifetime=5, damage=damage)
    
    def handle_collision(self):
        for enemy in self.game.state_machine.current_state.enemies.items:
            if enemy.rect.colliderect(self.rect):
                enemy.health -= self.damage
                self.destroy()
    
    def update(self):
        super().update()
        self.handle_collision()