from drawable import Drawable
import pygame
from fly import Fly
from frog import Frog
from text import Text
from hawks import Hawk
import random

if __name__ == "__main__":
    pygame.init()
    surface = pygame.display.set_mode((800, 600))
    BLACK = (0, 0, 0)
    
    
    flies = []
    for _ in range(10):
        x = random.randint(50, 750)
        y = random.randint(50, 550)
        fly = Fly(x, y, 10, BLACK)
        flies.append(fly)
            
    hawks = []
    for _ in range(2):  
        while True:
            x = random.randint(100, 700)
            y = random.randint(-100, -50)
            distance = ((x - 400) ** 2 + (y - 300)**2)**0.5
            if distance > 150:
                break
        hawk = Hawk(x, y)
        hawks.append(hawk)
        
    froggy = Frog(400, 300)
    
    
    numEaten = 0
    myScoreBoard = Text('Score: 0', 10, 10)
    gameOver = False
    gameOverText = Text('GAME OVER - Click to restart', 0, 0, (255, 0, 0), 36)
    winText = Text('YOU WIN! 100 Flies Caught! Click to play again', 0, 0, (0, 255, 0), 36)
    Victory = False
    
    fpsClock = pygame.time.Clock()
    running = True
    print("Welcome to the Pond")
    
    while running:
        surface.fill((0, 0, 255))
        if not gameOver and not Victory:
            for fly in flies:
                if fly.isVisible():
                    fly.draw(surface)
                    fly.move()
            
            for hawk in hawks:
                hawk.draw(surface)
                hawk.update(froggy)
            
            froggy.draw(surface)
            myScoreBoard.draw(surface)
            
            for fly in flies:
                if froggy.intersects(fly) and fly.isVisible():
                    fly.setVisible(False)
                    numEaten += 1
                    myScoreBoard.setMessage('Score: ' + str(numEaten))
                    
                    fly.setVisible(True)
                    fly.setLoc((random.randint(50, 750), random.randint(50, 550)))
            
            if numEaten == 100:
                Victory = True
            
            for hawk in hawks:
                if froggy.intersects(hawk) and hawk.isVisible():
                    gameOver = True
        
        elif Victory:
            winText.draw(surface)
            for event in pygame.event.get():
                if event.type == pygame.MOUSEBUTTONDOWN:
                    Victory = False
                    numEaten = 0
                    myScoreBoard.setMessage('Score: 0')
                    froggy.setLoc((400, 300))
                    
                    for fly in flies:
                        fly.setVisible(True)
                        fly.setLoc((random.randint(50, 750), random.randint(50, 550)))
                    
                    for hawk in hawks:
                        while True:
                            x = random.randint(100, 700)
                            y = random.randint(100, 500)
                            distance = ((x - 400)**2 + (y - 300)**2)**0.5
                            if distance > 150:
                                break
                        hawk.setLoc((x, y))
        
        elif gameOver:
            gameOverText.draw(surface)
            for event in pygame.event.get():
                if event.type == pygame.MOUSEBUTTONDOWN:
                    gameOver = False
                    numEaten = 0
                    myScoreBoard.setMessage('Score: 0')
                    froggy.setLoc((400, 300))
                    
                    for fly in flies:
                        fly.setVisible(True)
                        fly.setLoc((random.randint(50, 750), random.randint(50, 550)))
                    
                    for hawk in hawks:
                        while True:
                            x = random.randint(100, 700)
                            y = random.randint(100, 500)
                            distance = ((x - 400)**2 + (y - 300)**2)**0.5
                            if distance > 150:
                                break
                        hawk.setLoc((x, y))
        
        if not gameOver and not Victory:
            froggy.follow_mouse()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                
        pygame.display.update()
        fpsClock.tick(30) 
        
    pygame.quit()

