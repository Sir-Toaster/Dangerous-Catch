from drawable import Drawable
import pygame
import math
import random 

class Hawk(Drawable):
    def __init__(self, x=0, y=0, size=20, color=(139, 69, 19)):  
        super().__init__(x, y)
        self.__size = size
        self.__color = color
        self.__speed = 2
        self.__dive_speed = 4
        self.__is_diving = False
        self.__dive_cooldown = 0
        self.__normal_speed = 2
        self.__direction_x = random.choice([-1, 1])
        self.__direction_y = random.choice([-1, 1])
        
    def draw(self, surface):
        if self.isVisible():
            location = self.getLoc()
            x, y = location
            
            if self.__is_diving:
                points = [(x, y - self.__size), (x - self.__size, y + self.__size),  (x + self.__size, y + self.__size)   ]
            else:
                points = [(x + self.__size, y), (x - self.__size, y - self.__size), (x - self.__size, y + self.__size)]
            
            pygame.draw.polygon(surface, self.__color, points)
            
    def get_rect(self):
        location = self.getLoc()
        size = self.__size
        return pygame.Rect(location[0] - size, location[1] - size, 2 * size, 2 * size)
    
    def update(self, target):
        current_x, current_y = self.getLoc()
        target_x, target_y = target.getLoc()
        
        dx = target_x - current_x
        dy = target_y - current_y
        distance = math.sqrt(dx*dx + dy*dy)
        
        if distance < 200 and self.__dive_cooldown <= 0 and not self.__is_diving:
            self.__is_diving = True
            self.__speed = self.__dive_speed
        
        if self.__is_diving:
            if distance > 0:
                new_x = current_x + (dx/distance) * self.__speed
                new_y = current_y + (dy/distance) * self.__speed
                self.setLoc((new_x, new_y))
            
            if distance < 10 or distance > 400:
                self.__is_diving = False
                self.__speed = 3
                self.__dive_cooldown = 60
                self.__direction_x = random.choice([-1, 1])
                self.__direction_y = random.choice([-1, 1])
        
        else:
            self.__dive_cooldown -= 1
            
            new_x = current_x + self.__direction_x * self.__speed
            new_y = current_y + self.__direction_y * self.__speed
            
            surface = pygame.display.get_surface()
            width, height = surface.get_size()
            
            if new_x <= self.__size or new_x >= width - self.__size:
                self.__direction_x *= -1
            if new_y <= self.__size or new_y >= height - self.__size:
                self.__direction_y *= -1
            
            new_x = max(self.__size, min(width - self.__size, new_x))
            new_y = max(self.__size, min(height - self.__size, new_y))
            
            self.setLoc((new_x, new_y))
    
    def getSpeed(self):
        return self.__speed
    
    def setSpeed(self, speed):
        self.__speed = speed