import pygame
import sys
import random

# Project Done BY: Arun Kumar N A, git hub link : https://github.com/ArunTechie2005











# Initialize pygame
pygame.init()

# Screen setup
WIDTH, HEIGHT = 800, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Dino Adventure")
clock = pygame.time.Clock()

# Dino properties
dino_width, dino_height = 50, 50
dino_x = 50
dino_y = HEIGHT - dino_height - 40
dino_y_velocity = 0
is_jumping = False

# Game mechanics
gravity = 1
jump_strength = -15
FPS = 30
score = 0
level = 1
jumps_per_level = 5
cactus_speed = 5
cactus_timer = 0
cactus_interval = 100
ground_height = 40
game_over = False
ending_scene = False
cross_line_x = WIDTH + 300
falling = False

# Cactus setup
cactus_width, cactus_height = 40, 60
cactus_list = []

# Load images from "game pic" folder
try:
    dino_img = pygame.image.load("C:/Users/ARUN KUMAR/Downloads/DinoGame/gamepic/dinooark.png")
    dino_img = pygame.transform.scale(dino_img, (dino_width, dino_height))

    cactus_img = pygame.image.load("C:/Users/ARUN KUMAR/Downloads/DinoGame/gamepic/cactuss.png")
    cactus_img = pygame.transform.scale(cactus_img, (cactus_width, cactus_height))

    couple_img = pygame.image.load("C:/Users/ARUN KUMAR/Downloads/DinoGame/gamepic/dinoclouds.png")
    couple_img = pygame.transform.scale(couple_img, (200, 120))  # Adjust as needed
except Exception as e:
    print("❌ Error loading images:", e)
    pygame.quit()
    sys.exit()

# Font
font = pygame.font.SysFont(None, 32)

def draw_text(text, x, y, color=(0, 0, 0)):
    label = font.render(text, True, color)
    screen.blit(label, (x, y))

def draw_ground():
    pygame.draw.rect(screen, (255, 255, 255), (0, HEIGHT - ground_height, WIDTH, ground_height))

def draw_dino(x, y):
    screen.blit(dino_img, (x, y))

def draw_cactus(x, y):
    screen.blit(cactus_img, (x, y))

# Game loop
running = True
while running:
    clock.tick(FPS)
    screen.fill((135, 206, 250))  # Sky blue background

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if not game_over and not ending_scene:
            if event.type == pygame.KEYDOWN and not is_jumping:
                if event.key == pygame.K_SPACE or event.key == pygame.K_UP:
                    dino_y_velocity = jump_strength
                    is_jumping = True

    if not game_over:
        # Gravity and jump
        dino_y += dino_y_velocity
        dino_y_velocity += gravity

        if dino_y >= HEIGHT - dino_height - ground_height:
            dino_y = HEIGHT - dino_height - ground_height
            is_jumping = False

        # Cactus generation
        if not ending_scene:
            cactus_timer += 1
            if cactus_timer > cactus_interval:
                cactus_timer = 0
                cactus_list.append([WIDTH, HEIGHT - cactus_height - ground_height])

        # Move and draw cacti
        for cactus in cactus_list:
            cactus[0] -= cactus_speed
            draw_cactus(cactus[0], cactus[1])

        cactus_list = [c for c in cactus_list if c[0] > -cactus_width]

        # Collision detection
        dino_rect = pygame.Rect(dino_x, dino_y, dino_width, dino_height)
        for cactus in cactus_list:
            cactus_rect = pygame.Rect(cactus[0], cactus[1], cactus_width, cactus_height)
            if dino_rect.colliderect(cactus_rect):
                game_over = True

        # Score and level
        for cactus in cactus_list:
            if cactus[0] + cactus_width < dino_x:
                score += 1
                cactus_list.remove(cactus)
                if score % jumps_per_level == 0 and level < 5:
                    level += 1
                    cactus_speed += 1

                if level == 5 and score >= jumps_per_level * 5:
                    ending_scene = True
                    cactus_list.clear()

        # Ending scene
        if ending_scene:
            draw_text("Final Level... Cross the red line →", 400, 50)
            cross_line_x -= cactus_speed
            pygame.draw.line(screen, (255, 0, 0), (cross_line_x, 0), (cross_line_x, HEIGHT), 4)
            screen.blit(couple_img, (WIDTH - 200, HEIGHT - ground_height - 120))

            if dino_x + dino_width > cross_line_x:
                falling = True
                dino_y_velocity = 5
                game_over = True

        # Draw scene
        draw_dino(dino_x, dino_y)
        draw_ground()
        draw_text(f"Score: {score}", 10, 10)
        draw_text(f"Level: {level}", 10, 40)

    else:
        if falling:
            dino_y += dino_y_velocity
            draw_ground()
            screen.blit(couple_img, (WIDTH - 200, HEIGHT - ground_height - 120))
            draw_dino(dino_x, dino_y)
            if dino_y > HEIGHT:
                draw_text("💔 Dino ate the cactus and died...", 200, 150, (255, 0, 0))
                pygame.display.flip()
                pygame.time.delay(3000)
                running = False
        else:
            draw_text("💀 Game Over", WIDTH // 2 - 80, HEIGHT // 2, (255, 0, 0))
            pygame.display.flip()
            pygame.time.delay(3000)
            running = False

    pygame.display.flip()

pygame.quit()
sys.exit()
