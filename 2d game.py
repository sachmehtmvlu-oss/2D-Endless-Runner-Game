import pygame
import random
import sys

pygame.init()

# ---------------- SCREEN ----------------
WIDTH, HEIGHT = 900, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Shadow Runner")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)

# ---------------- COLORS ----------------
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY = (130, 130, 130)

# ---------------- PLAYER ----------------
player = pygame.Rect(100, 350, 40, 60)   # x, y, width, height
gravity = 1
jump_force = -18
velocity_y = 0
on_ground = True
sliding = False

# ---------------- GAME VARIABLES ----------------
obstacles = []
score = 0
speed = 4
game_state = "MENU"   # MENU, PLAYING, GAMEOVER
difficulty = "Easy"

# ---------------- FUNCTIONS ----------------
def draw_text(text, x, y):
    """Draw text on screen at (x, y)."""
    img = font.render(text, True, WHITE)
    screen.blit(img, (x, y))

def reset_game():
    """Reset player and game variables."""
    global obstacles, score, velocity_y, on_ground, sliding
    obstacles = []
    score = 0
    player.x, player.y = 100, 350
    player.height = 60
    velocity_y = 0
    on_ground = True
    sliding = False

def set_difficulty(level):
    """Set game speed based on difficulty."""
    global speed, difficulty
    difficulty = level
    speeds = {"Easy": 4, "Medium": 6, "Hard": 8}
    speed = speeds[level]

# ---------------- MAIN LOOP ----------------
running = True
while running:
    screen.fill(GRAY)

    # -------- EVENTS --------
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # MENU INPUT
        if game_state == "MENU" and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_1:
                set_difficulty("Easy"); reset_game(); game_state = "PLAYING"
            elif event.key == pygame.K_2:
                set_difficulty("Medium"); reset_game(); game_state = "PLAYING"
            elif event.key == pygame.K_3:
                set_difficulty("Hard"); reset_game(); game_state = "PLAYING"

        # GAME INPUT
        if game_state == "PLAYING":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and on_ground:   # Jump
                    velocity_y = jump_force
                    on_ground = False
                elif event.key == pygame.K_DOWN:            # Slide
                    sliding = True
                    player.height = 35
                    player.y = 375
                elif event.key == pygame.K_LEFT:            # Move left
                    player.x = max(0, player.x - 20)
                elif event.key == pygame.K_RIGHT:           # Move right
                    player.x = min(200, player.x + 20)

            if event.type == pygame.KEYUP and event.key == pygame.K_DOWN:
                sliding = False
                player.height = 60
                player.y = 350

        # GAME OVER INPUT
        if game_state == "GAMEOVER" and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:   # Restart
                reset_game(); game_state = "PLAYING"
            elif event.key == pygame.K_m: # Back to menu
                game_state = "MENU"
            elif event.key == pygame.K_q: # Quit
                running = False

    # -------- MENU SCREEN --------
    if game_state == "MENU":
        draw_text("SHADOW RUNNER", 350, 120)
        draw_text("1. Easy", 400, 200)
        draw_text("2. Medium", 400, 240)
        draw_text("3. Hard", 400, 280)
        draw_text("Press 1 / 2 / 3", 340, 340)

    # -------- PLAYING SCREEN --------
    elif game_state == "PLAYING":
        # Gravity
        velocity_y += gravity
        player.y += velocity_y

        if player.y >= 350 and not sliding:
            player.y = 350
            velocity_y = 0
            on_ground = True

        # Create obstacles
        if not obstacles or obstacles[-1].x < WIDTH - random.randint(250, 400):
            obstacles.append(pygame.Rect(WIDTH, 370, 30, 40))

        # Move obstacles
        for obs in obstacles:
            obs.x -= speed
        obstacles = [obs for obs in obstacles if obs.x > -50]

        # Collision check
        for obs in obstacles:
            if player.colliderect(obs):
                game_state = "GAMEOVER"

        score += 1

        # Draw everything
        pygame.draw.rect(screen, BLACK, (0, 410, WIDTH, 90))   # Ground
        pygame.draw.rect(screen, BLACK, player)                # Player
        for obs in obstacles:                                  # Obstacles
            pygame.draw.rect(screen, BLACK, obs)

        draw_text(f"Score: {score}", 20, 20)
        draw_text(f"Level: {difficulty}", 20, 50)

    # -------- GAME OVER SCREEN --------
    elif game_state == "GAMEOVER":
        draw_text("GAME OVER", 370, 180)
        draw_text(f"Score: {score}", 390, 220)
        draw_text("R - Restart", 360, 260)
        draw_text("M - Menu", 360, 300)
        draw_text("Q - Quit", 360, 340)

    pygame.display.update()
    clock.tick(60)

pygame.quit()
sys.exit()
