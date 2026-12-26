import sys
import pygame
from character import Character
from settings import Settings

class GameCharacter:
    """Overall class to manage game assets and behavior."""
    
    def __init__(self):
        """Initialize the game, and create game resources."""
        pygame.init()
        self.clock = pygame.time.Clock()
        self.settings = Settings()
        self.screen = pygame.display.set_mode((self.settings.screen_width, self.settings.screen_height))
        pygame.display.set_caption("Blue sky")
        
        self.character = Character(self)
        
        # Set the background color.
        self.bg_color = (0, 0, 255)

    def run_game(self):
        """Start the main loop for the game."""
        while True:
            self._check_events()
            self._update_screen()
            self.clock.tick(60)
            
    def _check_events(self):
        """Start the main loop for the game."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()

    def _update_screen(self):
        """Update images on the screen, and flip to the new screen."""
        self.screen.fill(self.settings.bg_color)
        self.character.blitme()
        
        pygame.display.flip()
        
if __name__ == '__main__':
    # Make a game instance, and run the game.
    game = GameCharacter()
    game.run_game()