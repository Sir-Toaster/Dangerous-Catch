import pygame
from abc import ABC, abstractmethod

class Drawable(ABC):
    
    def __init__(self, x = 0, y = 0, visible = True):
        self.__x = x
        self.__y = y
        self.__visible = True
        
    def getLoc(self):
        return (self.__x, self.__y)
        
    def setLoc(self, p):
        self.__x = p[0]
        self.__y = p[1]
        
    def isVisible(self):
        return self.__visible
    
    def setX(self, x):
        self.__x = x
        
    def setY(self, y):
        self.__y = y
    
    def setVisible(self, visible):
        self.__visible = visible
    
    def intersects(self, other):  
        rect1 = self.get_rect()
        rect2 = other.get_rect()
        if (rect1.x < rect2.x + rect2.width) and \
           (rect1.x + rect1.width > rect2.x) and \
           (rect1.y < rect2.y + rect2.height) and \
           (rect1.height + rect1.y > rect2.y):
            return True
        return False
    
    @abstractmethod
    def draw(self, surface):
        pass
    @abstractmethod
    def get_rect(self):
        pass
    
   