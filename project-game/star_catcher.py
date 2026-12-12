import pygame
import random

# Initialize Pygame
pygame.init()

# Screen setup
WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Star Catcher Game")

clock = pygame.time.Clock()

# Fonts
font = pygame.font.SysFont(None, 40)
big_font = pygame.font.SysFont(None, 70)

# Colours
BG = (20, 25, 60)
WHITE = (255, 255, 255)
YELLOW = (255, 220, 0)
BLUE = (50, 150, 255)
RED = (255, 70, 70)

# Player setup
player = pygame.Rect(350, 530, 100, 25)
player_speed = 7

# Star setup
stars = []
star_speed = 5
last_spawn = pygame.time.get_ticks()

# Score
score = 0
missed = 0
game_over = False

# Main game loop
running = True

while running:

    # Handle events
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

        # Keep player inside screen
        player.x = max(0, min(WIDTH - player.width, player.x))

        # Generate stars
        current_time = pygame.time.get_ticks()

        if current_time - last_spawn > 800:
            x = random.randint(20, WIDTH - 40)
            stars.append(pygame.Rect(x, 0, 20, 20))
            last_spawn = current_time

        # Move and collect stars
        for star in stars[:]:

            star.y += star_speed

            if player.colliderect(star):
                score += 1
                stars.remove(star)

            elif star.y > HEIGHT:
                missed += 1
                stars.remove(star)

        # Check game over
        if missed >= 5:
            game_over = True

    # Draw background
    screen.fill(BG)

    # Draw player
    pygame.draw.rect(screen, BLUE, player)

    # Draw stars
    for star in stars:
        pygame.draw.circle(
            screen,
            YELLOW,
            star.center,
            12
        )

    # Display score
    score_text = font.render(
        f"Score: {score}", True, WHITE
    )

    missed_text = font.render(
        f"Missed: {missed}/5", True, WHITE
    )

    screen.blit(score_text, (20, 20))
    screen.blit(missed_text, (600, 20))

    # Game over screen
    if game_over:

        message = big_font.render(
            "GAME OVER!", True, RED
        )

        restart = font.render(
            "Press R to Restart", True, WHITE
        )

        screen.blit(message, (250, 250))
        screen.blit(restart, (285, 320))

        # Restart game
        if keys[pygame.K_r]:
            player.x = 350
            stars.clear()
            score = 0
            missed = 0
            game_over = False
            last_spawn = pygame.time.get_ticks()

    # Update display
    pygame.display.update()

    clock.tick(60)

# Quit game
pygame.quit()