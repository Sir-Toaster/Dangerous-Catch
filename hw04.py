import asyncio
import random
import pygame

from fly import Fly
from frog import Frog
from text import Text
from hawks import Hawk


WIDTH = 800
HEIGHT = 600

BLACK = (0, 0, 0)
BLUE = (0, 0, 255)


def create_flies():
    flies = []

    for _ in range(10):
        x = random.randint(50, 750)
        y = random.randint(50, 550)

        flies.append(Fly(x, y, 10, BLACK))

    return flies


def create_hawks():
    hawks = []

    for _ in range(2):
        while True:
            x = random.randint(100, 700)
            y = random.randint(-100, -50)

            distance = ((x - 400) ** 2 + (y - 300) ** 2) ** 0.5

            if distance > 150:
                break

        hawks.append(Hawk(x, y))

    return hawks


def reset_game(frog, flies, hawks, scoreboard):
    frog.setLoc((400, 300))
    scoreboard.setMessage("Score: 0")

    for fly in flies:
        fly.setVisible(True)
        fly.setLoc((
            random.randint(50, 750),
            random.randint(50, 550)
        ))

    for hawk in hawks:
        while True:
            x = random.randint(100, 700)
            y = random.randint(100, 500)

            distance = ((x - 400) ** 2 + (y - 300) ** 2) ** 0.5

            if distance > 150:
                break

        hawk.setLoc((x, y))


async def main():

    pygame.init()

    surface = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Dangerous Catch")

    flies = create_flies()
    hawks = create_hawks()

    froggy = Frog(400, 300)

    numEaten = 0

    myScoreBoard = Text("Score: 0", 10, 10)

    gameOverText = Text(
        "GAME OVER - Click to restart",
        0, 0, (255, 0, 0), 36
    )

    winText = Text(
        "YOU WIN! 100 Flies Caught! Click to play again",
        0, 0, (0, 255, 0), 36
    )

    gameOver = False
    Victory = False
    running = True

    print("Welcome to the Pond")

    while running:

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.MOUSEBUTTONDOWN:

                if gameOver or Victory:
                    reset_game(
                        froggy,
                        flies,
                        hawks,
                        myScoreBoard
                    )

                    numEaten = 0
                    gameOver = False
                    Victory = False

        surface.fill(BLUE)

        if not gameOver and not Victory:

            for fly in flies:
                if fly.isVisible():
                    fly.draw(surface)
                    fly.move()

            for hawk in hawks:
                hawk.draw(surface)
                hawk.update(froggy)

            froggy.follow_mouse()
            froggy.draw(surface)

            myScoreBoard.draw(surface)

            for fly in flies:

                if froggy.intersects(fly) and fly.isVisible():

                    fly.setVisible(False)

                    numEaten += 1

                    myScoreBoard.setMessage(
                        "Score: " + str(numEaten)
                    )

                    fly.setVisible(True)

                    fly.setLoc((
                        random.randint(50, 750),
                        random.randint(50, 550)
                    ))

            if numEaten >= 100:
                Victory = True

            for hawk in hawks:

                if froggy.intersects(hawk) and hawk.isVisible():
                    gameOver = True

        elif Victory:

            winText.draw(surface)

        elif gameOver:

            gameOverText.draw(surface)

        pygame.display.update()
        await asyncio.sleep(0)

    pygame.quit()

asyncio.run(main())