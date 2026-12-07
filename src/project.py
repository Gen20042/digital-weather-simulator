
import pygame

# Window settings
WIDTH = 900
HEIGHT = 600
FPS = 60

# Colors
LAVENDER = (190, 175, 230)
WHITE = (255, 255, 255)


def main():
    pygame.init()

    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Digital Weather Simulator")

    clock = pygame.time.Clock()
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill(LAVENDER)

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()


if __name__ == "__main__":
    main()
