import pygame
import random

# Initialize Pygame
pygame.init()

# Screen settings
WIDTH = 600
HEIGHT = 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Car Racing Game")

clock = pygame.time.Clock()

# Colours
BLACK = (20, 20, 20)
WHITE = (255, 255, 255)
GREEN = (30, 130, 50)
GRAY = (80, 80, 80)
RED = (220, 30, 30)
BLUE = (30, 100, 255)
YELLOW = (255, 220, 0)

# Fonts
font = pygame.font.SysFont(None, 40)
big_font = pygame.font.SysFont(None, 65)

# Road settings
ROAD_LEFT = 100
ROAD_RIGHT = 500

# Player car
player = pygame.Rect(275, 570, 50, 90)
player_speed = 7

# Enemy cars
enemies = []
enemy_speed = 6

# Game variables
score = 0
game_over = False
spawn_timer = 0
road_line_y = 0

# Main game loop
running = True

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    if not game_over:

        # Move player
        if keys[pygame.K_LEFT]:
            player.x -= player_speed

        if keys[pygame.K_RIGHT]:
            player.x += player_speed

        # Keep player on road
        if player.left < ROAD_LEFT:
            player.left = ROAD_LEFT

        if player.right > ROAD_RIGHT:
            player.right = ROAD_RIGHT

        # Generate enemy cars
        spawn_timer += 1

        if spawn_timer >= 50:
            x = random.randint(ROAD_LEFT + 15, ROAD_RIGHT - 65)
            enemy = pygame.Rect(x, -100, 50, 90)
            enemies.append(enemy)
            spawn_timer = 0

        # Move enemy cars
        for enemy in enemies[:]:
            enemy.y += enemy_speed

            # Collision detection
            if player.colliderect(enemy):
                game_over = True

            # Increase score
            if enemy.top > HEIGHT:
                enemies.remove(enemy)
                score += 1

        # Move road markings
        road_line_y += 8

        if road_line_y >= 100:
            road_line_y = 0

    # Draw background
    screen.fill(GREEN)

    # Draw road
    pygame.draw.rect(
        screen,
        GRAY,
        (ROAD_LEFT, 0, 400, HEIGHT)
    )

    # Draw road borders
    pygame.draw.line(
        screen, WHITE,
        (ROAD_LEFT, 0),
        (ROAD_LEFT, HEIGHT), 5
    )

    pygame.draw.line(
        screen, WHITE,
        (ROAD_RIGHT, 0),
        (ROAD_RIGHT, HEIGHT), 5
    )

    # Draw road markings
    for y in range(-100, HEIGHT, 100):
        pygame.draw.rect(
            screen,
            WHITE,
            (295, y + road_line_y, 10, 50)
        )

    # Draw player car
    pygame.draw.rect(
        screen,
        BLUE,
        player,
        border_radius=8
    )

    # Draw player windows
    pygame.draw.rect(
        screen,
        WHITE,
        (player.x + 10, player.y + 15, 30, 20)
    )

    # Draw enemy cars
    for enemy in enemies:
        pygame.draw.rect(
            screen,
            RED,
            enemy,
            border_radius=8
        )

        pygame.draw.rect(
            screen,
            YELLOW,
            (enemy.x + 10, enemy.y + 15, 30, 20)
        )

    # Display score
    score_text = font.render(
        "Score: " + str(score),
        True,
        WHITE
    )

    screen.blit(score_text, (15, 20))

    # Game over screen
    if game_over:

        over_text = big_font.render(
            "GAME OVER",
            True,
            RED
        )

        final_score = font.render(
            "Final Score: " + str(score),
            True,
            WHITE
        )

        restart_text = font.render(
            "Press R to Restart",
            True,
            YELLOW
        )

        screen.blit(over_text, (145, 270))
        screen.blit(final_score, (200, 340))
        screen.blit(restart_text, (155, 410))

        # Restart game
        if keys[pygame.K_r]:
            player.x = 275
            enemies.clear()
            score = 0
            enemy_speed = 6
            spawn_timer = 0
            road_line_y = 0
            game_over = False

    pygame.display.update()

    clock.tick(60)

pygame.quit()