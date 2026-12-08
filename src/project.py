
import pygame
import random
import math
from pathlib import Path
from PIL import Image, ImageSequence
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
SUNNY_SKY = (165, 217, 245)
SUN = (255, 218, 117)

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


# Animate the sun and moving clouds
def draw_sunshine(screen):
    time = pygame.time.get_ticks() / 1000

    sun_x = 450
    sun_y = 260

    # Rotating sun rays
    for i in range(12):
        angle = i * math.pi / 6 + time * 0.3

        start_x = sun_x + math.cos(angle) * 100
        start_y = sun_y + math.sin(angle) * 100

        end_x = sun_x + math.cos(angle) * 135
        end_y = sun_y + math.sin(angle) * 135

        pygame.draw.line(
            screen, SUN,
            (int(start_x), int(start_y)),
            (int(end_x), int(end_y)),
            7
        )

    # Draw the sun
    pygame.draw.circle(screen, SUN, (sun_x, sun_y), 80)

    # Slowly moving clouds
    for i in range(4):
        x = int((i * 260 + time * 20) % (WIDTH + 200)) - 100
        y = 90 + (i % 2) * 320

        pygame.draw.circle(screen, WHITE, (x, y), 35)
        pygame.draw.circle(screen, WHITE, (x + 40, y - 20), 45)
        pygame.draw.circle(screen, WHITE, (x + 80, y), 35)



# Draw scenery based on the selected weather
def draw_landscape(screen, weather):

    if weather == "rain":
        mountain = (130, 125, 157)
        hill = (119, 124, 152)
        ground = (98, 107, 130)
        tree = (70, 92, 105)

    elif weather == "snow":
        mountain = (131, 157, 187)
        hill = (220, 230, 243)
        ground = (244, 247, 255)
        tree = (129, 158, 175)

    else:
        mountain = (145, 183, 174)
        hill = (169, 211, 162)
        ground = (125, 187, 138)
        tree = (80, 140, 115)

    # Mountains
    pygame.draw.polygon(screen, mountain, [
        (0, 450), (180, 240), (400, 450)
    ])

    pygame.draw.polygon(screen, mountain, [
        (300, 450), (580, 270), (900, 450)
    ])

    # Rolling hills
    pygame.draw.ellipse(
        screen, hill, (-200, 380, 950, 400)
    )

    pygame.draw.ellipse(
        screen, ground, (250, 430, 850, 350)
    )

    # Pine trees
    for x, y in [(80, 470), (160, 510),
                 (720, 480), (820, 530)]:

        pygame.draw.rect(
            screen, (136, 115, 107),
            (x - 6, y, 12, 35)
        )

        pygame.draw.polygon(screen, tree, [
            (x, y - 90),
            (x - 35, y - 20),
            (x + 35, y - 20)
        ])

        pygame.draw.polygon(screen, tree, [
            (x, y - 55),
            (x - 45, y + 10),
            (x + 45, y + 10)
        ])

        # Snow on trees
        if weather == "snow":
            pygame.draw.polygon(screen, WHITE, [
                (x, y - 90),
                (x - 17, y - 55),
                (x + 17, y - 55)
            ])



# Draw the title and weather controls
def draw_interface(screen, weather, muted):
    title_font = pygame.font.SysFont("Arial", 28, bold=True)
    small_font = pygame.font.SysFont("Arial", 18)
    button_font = pygame.font.SysFont("Arial", 20, bold=True)

    panel = (250, 247, 255)
    text_color = (72, 64, 93)
    selected = (216, 199, 237)
    unselected = (237, 232, 245)

    # Top title panel
    pygame.draw.rect(
        screen, panel,
        (20, 20, 860, 65),
        border_radius=16
    )

    title = title_font.render(
        "Digital Weather Simulator", True, text_color
    )
    screen.blit(title, (40, 28))

    subtitle = small_font.render(
        "Explore the changing weather", True, text_color
    )
    screen.blit(subtitle, (40, 57))

    # Current weather indicator
    weather_names = {
        "rain": "Rainy Day",
        "snow": "Snowy Day",
        "sunny": "Sunny Day"
    }

    pygame.draw.rect(
        screen, selected,
        (710, 34, 150, 36),
        border_radius=12
    )

    label = button_font.render(
        weather_names[weather], True, text_color
    )
    screen.blit(label, label.get_rect(center=(785, 52)))

    # Bottom navigation panel
    pygame.draw.rect(
        screen, panel,
        (65, 535, 770, 50),
        border_radius=14
    )

    controls = [
        ("1 - Rain", "rain"),
        ("2 - Snow", "snow"),
        ("3 - Sunny", "sunny"),
        ("M - Off" if muted else "M - On", "sound"),
        ("ESC - Exit", "exit")
    ]

    for i, (name, mode) in enumerate(controls):
        x = 80 + i * 150

        if weather == mode:
            color = selected
        else:
            color = unselected

        pygame.draw.rect(
            screen, color,
            (x, 543, 140, 34),
            border_radius=8
        )

        text = button_font.render(name, True, text_color)
        screen.blit(
            text, text.get_rect(center=(x + 70, 560))
        )


# Play background audio based on the weather
def play_weather_sound(weather):
    sound_folder = Path(__file__).resolve().parent.parent / "assets" / "sounds"

    sounds = {
        "rain": "rain.wav",
        "snow": "snow.wav",
        "sunny": "sunny.mp3"
    }

    sound_file = sound_folder / sounds[weather]

    try:
        pygame.mixer.music.stop()
        pygame.mixer.music.load(str(sound_file))
        pygame.mixer.music.set_volume({"rain": 0.25, "snow": 0.10, "sunny": 0.15}[weather])
        pygame.mixer.music.play(-1)

    except (pygame.error, OSError) as error:
        print("Audio error:", error)
def load_duck_gif(filename):
    frames = []
    durations = []

    image_path = (
        Path(__file__).resolve().parent.parent
        / "assets" / "images" / filename
    )

    with Image.open(image_path) as gif:
        for frame in ImageSequence.Iterator(gif):
            duration = max(20, frame.info.get("duration", 100))
            frame = frame.convert("RGBA")

            frame.thumbnail((240, 185), Image.Resampling.LANCZOS)

            surface = pygame.image.frombytes(
                frame.tobytes(),
                frame.size,
                "RGBA"
            ).convert_alpha()

            frames.append(surface)
            durations.append(duration)

    return frames, durations
def draw_duck(screen, weather, duck_animations):
    frames, durations = duck_animations[weather]

    total_duration = sum(durations)
    animation_time = pygame.time.get_ticks() % total_duration

    frame_index = 0

    for i, duration in enumerate(durations):
        if animation_time < duration:
            frame_index = i
            break
        animation_time -= duration

    duck = frames[frame_index]

    duck_rect = duck.get_rect(midbottom=(450, 525))
    screen.blit(duck, duck_rect)
def main():
    pygame.init()

    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Digital Weather Simulator")
    duck_animations = {
        "rain": load_duck_gif("duck_rain.gif"),
        "snow": load_duck_gif("duck_snow.gif"),
        "sunny": load_duck_gif("duck_sunny.gif")
    }
    clock = pygame.time.Clock()

    drops = create_raindrops()
    flakes = create_snowflakes()

    weather = "rain"
    muted = False
    play_weather_sound(weather)
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    weather = "rain"
                    play_weather_sound(weather)

                elif event.key == pygame.K_2:
                    weather = "snow"
                    play_weather_sound(weather)
                elif event.key == pygame.K_3:
                    weather = "sunny"
                    play_weather_sound(weather)
                elif event.key == pygame.K_m:
                    muted = not muted
                elif event.key == pygame.K_ESCAPE:
                    running = False
                if pygame.mixer.get_init():
                    if muted:
                        pygame.mixer.music.set_volume(0)
                    else:
                        pygame.mixer.music.set_volume({"rain": 0.25, "snow": 0.10, "sunny": 0.15}[weather])

        
        if weather == "rain":
            screen.fill(RAIN_SKY)
            draw_landscape(screen, weather)
            draw_clouds(screen, CLOUD)
            draw_rain(screen, drops)

        elif weather == "snow":
            screen.fill(SNOW_SKY)
            draw_landscape(screen, weather)
            draw_clouds(screen, SNOW_CLOUD)
            draw_snow(screen, flakes)

        elif weather == "sunny":
            screen.fill(SUNNY_SKY)
            draw_landscape(screen, weather)
            draw_sunshine(screen)
            
        draw_duck(screen, weather, duck_animations)
        draw_interface(screen, weather, muted)
        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()


if __name__ == "__main__":
    main()
