import pygame
import time
import random

# Initialize Pygame
pygame.init()

# --- Configuration ---
# Screen Dimensions
WIDTH = 800
HEIGHT = 600

# Colors (R, G, B)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (213, 50, 80)
GREEN = (0, 255, 0)
BLUE = (50, 153, 213)

# Snake Settings
BLOCK_SIZE = 20  # Size of the snake/food square
SPEED = 15       # Frame rate (Speed of the snake)

# Setup Display
dis = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Python Snake Game by Gemini')

# Clock for controlling speed
clock = pygame.time.Clock()

# Fonts
font_style = pygame.font.SysFont("bahnschrift", 25)
score_font = pygame.font.SysFont("comicsansms", 35)

def user_score(score):
    value = score_font.render("Your Score: " + str(score), True, BLUE)
    dis.blit(value, [0, 0])

def message(msg, color):
    mesg = font_style.render(msg, True, color)
    # Center the text
    text_rect = mesg.get_rect(center=(WIDTH/2, HEIGHT/2))
    dis.blit(mesg, text_rect)

def gameLoop():
    game_over = False
    game_close = False

    # Initial Position (Center of screen)
    x1 = WIDTH / 2
    y1 = HEIGHT / 2

    # Initial Movement (Stationary)
    x1_change = 0
    y1_change = 0

    # Snake Body: List of [x, y] coordinates
    snake_list = []
    length_of_snake = 1

    # Generate first food position
    foodx = round(random.randrange(0, WIDTH - BLOCK_SIZE) / 20.0) * 20.0
    foody = round(random.randrange(0, HEIGHT - BLOCK_SIZE) / 20.0) * 20.0

    while not game_over:

        # --- Game Over Screen Loop ---
        while game_close == True:
            dis.fill(WHITE)
            message("Game Over! Press Q-Quit or C-Play Again", RED)
            user_score(length_of_snake - 1)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    if event.key == pygame.K_c:
                        gameLoop()

        # --- Event Handling (Controls) ---
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    x1_change = -BLOCK_SIZE
                    y1_change = 0
                elif event.key == pygame.K_RIGHT:
                    x1_change = BLOCK_SIZE
                    y1_change = 0
                elif event.key == pygame.K_UP:
                    y1_change = -BLOCK_SIZE
                    x1_change = 0
                elif event.key == pygame.K_DOWN:
                    y1_change = BLOCK_SIZE
                    x1_change = 0

        # --- Collision Check (Walls) ---
        if x1 >= WIDTH or x1 < 0 or y1 >= HEIGHT or y1 < 0:
            game_close = True
        
        # Apply movement
        x1 += x1_change
        y1 += y1_change
        
        dis.fill(BLACK) # Clear screen

        # Draw Food
        pygame.draw.rect(dis, GREEN, [foodx, foody, BLOCK_SIZE, BLOCK_SIZE])
        
        # Update Snake Body
        snake_head = []
        snake_head.append(x1)
        snake_head.append(y1)
        snake_list.append(snake_head)
        
        # Keep snake size correct (delete tail as it moves)
        if len(snake_list) > length_of_snake:
            del snake_list[0]

        # --- Collision Check (Self) ---
        for x in snake_list[:-1]:
            if x == snake_head:
                game_close = True

        # Draw Snake
        for x in snake_list:
            pygame.draw.rect(dis, WHITE, [x[0], x[1], BLOCK_SIZE, BLOCK_SIZE])

        user_score(length_of_snake - 1)
        pygame.display.update()

        # --- Eating Food Logic ---
        if x1 == foodx and y1 == foody:
            # Generate new food
            foodx = round(random.randrange(0, WIDTH - BLOCK_SIZE) / 20.0) * 20.0
            foody = round(random.randrange(0, HEIGHT - BLOCK_SIZE) / 20.0) * 20.0
            length_of_snake += 1

        clock.tick(SPEED)

    pygame.quit()
    quit()

# Start the game
if __name__ == "__main__":
    gameLoop()