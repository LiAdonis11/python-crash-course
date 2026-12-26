import pygame

class Character:
    """A class to manage the characters."""
    
    def __init__(self, character):
        """Initialize the character and its starting position."""
        self.screen = character.screen
        self.screen_rect = character.screen.get_rect()
        
        self.raw = pygame.image.load('images/li.bmp')
        self.image = pygame.transform.scale(self.raw, (60, 60))
        self.rect = self.image.get_rect()
        
        
        self.rect.midbottom = self.screen_rect.midbottom
        
    def blitme(self):
        self.screen.blit(self.image, self.rect)