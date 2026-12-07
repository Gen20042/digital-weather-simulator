
import pygame
import random
import math

# Window settings
WIDTH = 900
HEIGHT = 600
FPS = 60

# Colors
RAIN_SKY = (85, 80, 120)
CLOUD = (125, 120, 155)
RAIN = (170, 205, 255)

SNOW_SKY = (165, 187, 215)
SNOW_CLOUD = (225, 234, 245)
WHITE = (255, 255, 255)


# Create raindrops
def create_raindrops():
    drops = []

    for i in range(150):
        x = random.randint(0, WIDTH)
        y = random.randint(0, HEIGHT)
        speed = random.randint(5, 12)

        drops.append([x, y, speed])

    return drops


# Create snowflakes
def create_snowflakes():
    flakes = []

    for i in range(120):
        x = random.randint(0, WIDTH)
        y = random.randint(0, HEIGHT)
        speed = random.uniform(1, 3)
        size = random.randint(2, 5)

        flakes.append([x, y, speed, size])

    return flakes


# Draw clouds
def draw_clouds(screen, color):
    for x in range(50, WIDTH, 180):
        pygame.draw.circle(screen, color, (x, 80), 50)
        pygame.draw.circle(screen, color, (x + 45, 55), 55)
        pygame.draw.circle(screen, color, (x + 90, 80), 45)


# Animate raindrops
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


# Animate snowflakes
def draw_snow(screen, flakes):
    for flake in flakes:
        flake[1] += flake[2]
        flake[0] += math.sin(flake[1] / 30) * 0.8

        if flake[1] > HEIGHT:
            flake[0] = random.randint(0, WIDTH)
            flake[1] = random.randint(-100, 0)

        flake[0] %= WIDTH

        pygame.draw.circle(
            screen,
            WHITE,
            (int(flake[0]), int(flake[1])),
            flake[3]
        )


def main():
    pygame.init()

    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Digital Weather Simulator")

    clock = pygame.time.Clock()

    drops = create_raindrops()
    flakes = create_snowflakes()

    weather = "rain"
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    weather = "rain"

                elif event.key == pygame.K_2:
                    weather = "snow"

                elif event.key == pygame.K_ESCAPE:
                    running = False

        if weather == "rain":
            screen.fill(RAIN_SKY)
            draw_clouds(screen, CLOUD)
            draw_rain(screen, drops)

        elif weather == "snow":
            screen.fill(SNOW_SKY)
            draw_clouds(screen, SNOW_CLOUD)
            draw_snow(screen, flakes)

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()


if __name__ == "__main__":
    main()
