import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state

pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

def main():
    print("Starting Asteroids with pygame version: VERSION")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

# --- Game Loop ---
    while True:
        # Step 1: log state
        log_state()

        # Step 2: check for quit events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return  # exit the loop and end program

        # Step 3: draw the game (for now just fill black)
        screen.fill("black")

        # Step 4: refresh the display
        pygame.display.flip()

if __name__ == "__main__":
    main()
