import pygame
import random
import sys

# ----- SETTINGS -----
CELL_SIZE = 20
GRID_WIDTH = 30
GRID_HEIGHT = 20
WIDTH = GRID_WIDTH * CELL_SIZE
HEIGHT = GRID_HEIGHT * CELL_SIZE
FPS = 10

# Colors
BLACK = (20, 20, 20)
GREEN = (0, 200, 0)
DARK_GREEN = (0, 160, 0)
RED = (200, 0, 0)
WHITE = (240, 240, 240)

# Directions
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)


def random_food(snake):
    while True:
        pos = (random.randint(0, GRID_WIDTH - 1),
               random.randint(0, GRID_HEIGHT - 1))
        if pos not in snake:
            return pos


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Snake")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont(None, 36)

    snake = [(GRID_WIDTH // 2, GRID_HEIGHT // 2)]
    direction = RIGHT
    next_direction = RIGHT
    food = random_food(snake)
    score = 0
    alive = True

    while True:
        # ----- EVENTS -----
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()

                if event.key == pygame.K_UP:
                    next_direction = UP
                elif event.key == pygame.K_DOWN:
                    next_direction = DOWN
                elif event.key == pygame.K_LEFT:
                    next_direction = LEFT
                elif event.key == pygame.K_RIGHT:
                    next_direction = RIGHT
                elif event.key == pygame.K_r and not alive:
                    snake = [(GRID_WIDTH // 2, GRID_HEIGHT // 2)]
                    direction = RIGHT
                    next_direction = RIGHT
                    food = random_food(snake)
                    score = 0
                    alive = True

        if alive:
            # Prevent reversing
            if (next_direction[0] == -direction[0] and
                next_direction[1] == -direction[1]):
                next_direction = direction

            direction = next_direction
            head_x, head_y = snake[0]
            new_head = (head_x + direction[0], head_y + direction[1])

            # Collisions
            if (new_head[0] < 0 or new_head[0] >= GRID_WIDTH or
                new_head[1] < 0 or new_head[1] >= GRID_HEIGHT or
                new_head in snake):
                alive = False
            else:
                snake.insert(0, new_head)

                if new_head == food:
                    score += 1
                    food = random_food(snake)
                else:
                    snake.pop()

        # ----- DRAW -----
        screen.fill(BLACK)

        # Food
        fx, fy = food
        pygame.draw.rect(
            screen, RED,
            (fx * CELL_SIZE, fy * CELL_SIZE, CELL_SIZE, CELL_SIZE)
        )

        # Snake
        for i, (x, y) in enumerate(snake):
            color = GREEN if i == 0 else DARK_GREEN
            pygame.draw.rect(
                screen, color,
                (x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
            )

        # Score
        score_text = font.render(f"Score: {score}", True, WHITE)
        screen.blit(score_text, (10, 10))

        if not alive:
            msg = font.render("Game Over - Press R", True, WHITE)
            screen.blit(
                msg,
                (WIDTH // 2 - msg.get_width() // 2,
                 HEIGHT // 2 - msg.get_height() // 2)
            )

        pygame.display.flip()
        clock.tick(FPS)


if __name__ == "__main__":
    main()
