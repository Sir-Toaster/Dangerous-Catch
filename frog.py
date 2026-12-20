from drawable import Drawable
import pygame

class Frog(Drawable):
    
    def __init__(self, x=0, y=0, size=30, color=(0, 255, 0)):
        super().__init__(x, y)
        self.__size = size
        self.__color = color
        
    def draw(self, surface):
        if self.isVisible():
            pygame.draw.rect(surface, self.__color, self.get_rect())
        
    def get_rect(self):
        location = self.getLoc()
        size = self.__size
        return pygame.Rect(location[0] - size//2, location[1] - size//2, size, size)
    
    def follow_mouse(self):
        mouse_x, mouse_y = pygame.mouse.get_pos()
        self.setLoc((mouse_x, mouse_y))