import pygame

# how does pygame works?

def main():
    # first we need to initialize the modules, initializing pygame
    pygame.init()

    size = width, height = [720, 480]

    rectColor = pygame.Color(255, 255, 255)
    
    screen = pygame.display.set_mode(size)

    surf = pygame.Surface((100, 100), screen)
    surf.fill("white")

    posRect = pygame.Rect((10, 10), (500, 500))

    clock = pygame.time.Clock()

    running = True

    while running:
        # poll for the events first

        # check for the user clicking exit event
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # fill screen with colors to whipe last frame
        screen.fill("black")

        # render game
        rect = pygame.draw.rect(screen, rectColor, posRect)

        surf.

        # flip display to update
        pygame.display.flip()

        # limit clock to 60 so game will run at 60 fps
        clock.tick(60)
    
    pygame.quit()


if __name__ == "__main__":

    main()