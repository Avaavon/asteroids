import pygame
from constants import *
from logger import *
from player import *
from asteroid import *
from asteroidfield import *
import sys
from shots import *

def main():
    pygame.init()
    # new instance of GUI window 
    screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT)) 
    
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Player.containers = (updatable,drawable)
    player = Player(SCREEN_WIDTH/2,SCREEN_HEIGHT/2)

    asteroids = pygame.sprite.Group()
    Asteroid.containers = (asteroids,updatable,drawable)

    AsteroidField.containers = (updatable,)
    asteroid_field = AsteroidField() # created instance

    shots  = pygame.sprite.Group()
    Shot.containers = (shots, drawable, updatable)


    # clock variable for FPS restriction
    clock = pygame.time.Clock()
    dt = 0.0 # decimal num of seconds


    # GAME LOOP
    # 1. check for play inputs
    # 2. update game world
    # 3. draw to game screen
    while True:
        # INPUT
        log_state()
        for event in pygame.event.get():
            # if window closed -> exit game loop
            if event.type == pygame.QUIT:
                return
        
        # UPDATE
        screen.fill("black")
        updatable.update(dt) # move left/right?
        for obj in asteroids:
            if obj.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for shot in shots:
                if shot.collides_with(obj):
                    log_event("asteroid_shot")
                    shot.kill()
                    obj.split()

        # DRAW
        for obj in drawable:
            obj.draw(screen) # redraw player

        pygame.display.flip() # refresh screen

        # at end of each game loop
        # return time passed since last call
        # aka: delta time
        dt = clock.tick(60) / 1000

    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

# this line ensures that the main function 
# is called only when this file is run directly
# it won't run if it's imported as a module
# considered the "Pythonic" way to structure
# an executable program in Python

if __name__ == "__main__":
    main()
