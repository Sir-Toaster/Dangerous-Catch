from drawable import Drawable
import pygame
import random

class Fly(Drawable):
    
    def __init__(self, x = 0, y = 0, radius = 10, color = (0, 0, 0)):
        super().__init__(x, y)
        self.__radius = radius
        self.__color = color
        self.__xSpeed = random.randint(-5, 5)
        self.__ySpeed = random.randint(-5, 5)
        
    def draw(self, surface):
        if self.isVisible():
            location = self.getLoc()
            pygame.draw.circle(surface, self.__color, (int(location[0]), int(location[1])), self.__radius)
            
    def get_rect(self):
        location = self.getLoc()
        radius = self.__radius
        return pygame.Rect(location[0] - radius, location[1] - radius, 2 * radius, 2 * radius)
        
    def move(self):
        
        currentX, currentY = self.getLoc()
        newX = currentX + self.__xSpeed
        newY = currentY + self.__ySpeed
        
        surface = pygame.display.get_surface()
        width, height = surface.get_size()
        
        if newX <= 0 or newX >= width:
            self.__xSpeed *= -1
        if newY <= 0 or newY >= height:
            self.__ySpeed *= -1
            
        self.setX(newX)
        self.setY(newY)
    
    def getColor(self):
        return self.__color
        
    def setColor(self, color):
        self.__color = color
        
    def getRadius(self):
        return self.__radius
        
    def setRadius(self, radius):
        self.__radius = radius