from scripts.states.game_active import GameActive
from scripts.states.game_over import GameOver
from scripts.group import Group

class StateMachine:
    def __init__(self, game):
        self.current_state = GameActive(game)
        self.game = game
        
        self.all_sprites = self.current_state.all_sprites
        
    def swap_states(self, state):
        info = self.current_state.cleanup()
        if state == 1:
            self.current_state = GameOver(self.game, info)
        elif state == 0:
            self.current_state = GameActive(self.game)
    def handle_events(self, event):
        self.current_state.handle_events(event)
    
    def run(self):
        self.current_state.run()
        