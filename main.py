import pygame
from constants import *
from logger import log_state

def main():
    pygame.init()
    # new instance of GUI window 
    screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT)) 
    
    # game loop
    # 1. check for play inputs
    # 2. update game world
    # 3. draw to game screen
    while True:
        log_state()
        for event in pygame.event.get():
            # if window closed -> exit game loop
            if event.type == pygame.QUIT
                return
            
            pass
        screen.fill("black")
        pygame.display.flip() # refresh screen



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
