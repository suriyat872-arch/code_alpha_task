print ("snake Game Started")
import pygame
import random
import sys

pygame.init()

# Screen settings
WIDTH = 600
HEIGHT = 400
CELL_SIZE = 20

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

clock = pygame.time.Clock()

# Colors
BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
RED = (255, 0, 0)
WHITE = (255, 255, 255)

font = pygame.font.SysFont(None, 35)

def create_food(snake):
    while True:
        food = (
            random.randrange(0, WIDTH, CELL_SIZE),
            random.randrange(0, HEIGHT, CELL_SIZE)
        )
        if food not in snake:
            return food

def show_message(message, y):
    text = font.render(message, True, WHITE)
    screen.blit(text, (WIDTH // 2 - text.get_width() // 2, y))

def game():
    snake = [(300, 200), (280, 200), (260, 200)]
    direction = (CELL_SIZE, 0)
    next_direction = direction

    food = create_food(snake)
    score = 0
    game_over = False

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if not game_over:
                    if event.key == pygame.K_UP and direction != (0, CELL_SIZE):
                        next_direction = (0, -CELL_SIZE)
                    elif event.key == pygame.K_DOWN and direction != (0, -CELL_SIZE):
                        next_direction = (0, CELL_SIZE)
                    elif event.key == pygame.K_LEFT and direction != (CELL_SIZE, 0):
                        next_direction = (-CELL_SIZE, 0)
                    elif event.key == pygame.K_RIGHT and direction != (-CELL_SIZE, 0):
                        next_direction = (CELL_SIZE, 0)
                else:
                    if event.key == pygame.K_r:
                        return
                    elif event.key == pygame.K_q:
                        pygame.quit()
                        sys.exit()

        if not game_over:
            direction = next_direction

            head = (
                snake[0][0] + direction[0],
                snake[0][1] + direction[1]
            )

            eating = head == food
            body_to_check = snake if eating else snake[:-1]

            # Collision detection
            if (
                head[0] < 0 or head[0] >= WIDTH
                or head[1] < 0 or head[1] >= HEIGHT
                or head in body_to_check
            ):
                game_over = True
            else:
                snake.insert(0, head)

                if eating:
                    score += 1
                    food = create_food(snake)
                else:
                    snake.pop()

        screen.fill(BLACK)

        # Draw food
        pygame.draw.rect(
            screen, RED,
            (food[0], food[1], CELL_SIZE, CELL_SIZE)
        )

        # Draw snake
        for part in snake:
            pygame.draw.rect(
                screen, GREEN,
                (part[0], part[1], CELL_SIZE, CELL_SIZE)
            )

        score_text = font.render(f"Score: {score}", True, WHITE)
        screen.blit(score_text, (10, 10))

        if game_over:
            show_message("GAME OVER!", 150)
            show_message("Press R to Restart or Q to Quit", 195)

        pygame.display.update()
        clock.tick(10)

while True:
    game()
