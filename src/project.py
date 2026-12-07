
import pygame
import random

# Window settings
WIDTH = 900
HEIGHT = 600
FPS = 60

# Colors
RAIN_SKY = (85, 80, 120)
CLOUD = (125, 120, 155)
RAIN = (170, 205, 255)


# Create raindrops with random positions and speeds
def create_raindrops():
    drops = []

    for i in range(150):
        x = random.randint(0, WIDTH)
        y = random.randint(0, HEIGHT)
        speed = random.randint(5, 12)

        drops.append([x, y, speed])

    return drops


# Draw clouds using circles
def draw_clouds(screen):
    for x in range(50, WIDTH, 180):
        pygame.draw.circle(screen, CLOUD, (x, 80), 50)
        pygame.draw.circle(screen, CLOUD, (x + 45, 55), 55)
        pygame.draw.circle(screen, CLOUD, (x + 90, 80), 45)


# Move and draw the raindrops
def draw_rain(screen, drops):
    for drop in drops:
        drop[1] += drop[2]

        if drop[1] > HEIGHT:
            drop[0] = random.randint(0, WIDTH)
            drop[1] = random.randint(-100, 0)

        x = drop[0]
        y = drop[1]

        pygame.draw.line(
            screen, RAIN,
            (x, y),
            (x - 3, y + 15),
            2
        )


def main():
    pygame.init()

    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Digital Weather Simulator")

    clock = pygame.time.Clock()
    drops = create_raindrops()
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill(RAIN_SKY)

        draw_clouds(screen)
        draw_rain(screen, drops)

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()


if __name__ == "__main__":
    main()
