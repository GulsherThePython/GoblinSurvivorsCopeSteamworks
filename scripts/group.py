class Group:
    def __init__(self, game):
        self.items = []
        self.game = game
    
    def add(self, sprite):
        self.items.append(sprite)

    def remove(self, sprite):
        self.items.remove(sprite)
    
    def get(self, index):
        return self.items[index]
    
    def len(self):
        return len(self.items)
    
    def add_group(self, group):
        for item in group.items:
            if item not in self.items:
                self.add(item)
    
    def empty(self):
        self.items = []
    
    def render(self):
        for sprite in self.items:
            if not hasattr(sprite, "render"):
                self.game.screen.blit(sprite.img, sprite.rect.topleft - self.game.state_machine.current_state.camera.offset)
                if hasattr(sprite, "health_bar"):
                    sprite.health_bar.render()
            else:
                sprite.render()
    
    def update(self):
        for sprite in self.items:
            try:
                sprite.update()
                try:
                    sprite.health_bar.update()
                except AttributeError:
                    pass
            except AttributeError:
                pass