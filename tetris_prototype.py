import pygame
import random

# Initialize Pygame
pygame.init()

# Screen dimensions and block size
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 700
BLOCK_SIZE = 30
GRID_WIDTH = 10  # Number of blocks horizontally
GRID_HEIGHT = 20  # Number of blocks vertically

# Padding for centering the grid
GRID_OFFSET_X = (SCREEN_WIDTH - GRID_WIDTH * BLOCK_SIZE) // 2
GRID_OFFSET_Y = (SCREEN_HEIGHT - GRID_HEIGHT * BLOCK_SIZE) // 2

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY = (50, 50, 50)
COLORS = [
    (128, 0, 128),  # T-shape (purple)
    (255, 255, 0),  # O-shape (yellow)
    (0, 255, 0),    # S-shape (green)
    (255, 0, 0),    # Z-shape (red)
    (0, 255, 255),  # I-shape (cyan)
    (255, 165, 0),  # L-shape (orange)
    (0, 0, 255)     # J-shape (blue)
]

# Shapes
SHAPES = [
    [[1, 1, 1], [0, 1, 0]],  # T-shape
    [[1, 1], [1, 1]],        # O-shape
    [[1, 1, 0], [0, 1, 1]],  # S-shape
    [[0, 1, 1], [1, 1, 0]],  # Z-shape
    [[1, 1, 1, 1]],          # I-shape
    [[1, 1, 1], [1, 0, 0]],  # L-shape
    [[1, 1, 1], [0, 0, 1]]   # J-shape
]

# Initialize screen
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Tetris")

# Clock for controlling the frame rate
clock = pygame.time.Clock()

# Create an empty grid
grid = [[0 for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]

# Global variables for score and next piece
score = 0
next_piece, next_color = None, None

# Function to rotate a piece
def rotate_piece(piece):
    return [list(row) for row in zip(*piece[::-1])]

# Function to create a new piece with a random shape and color
def create_piece():
    shape_index = random.randint(0, len(SHAPES) - 1)
    return SHAPES[shape_index], COLORS[shape_index]

# Function to draw the grid
def draw_grid():
    for y in range(GRID_HEIGHT):
        for x in range(GRID_WIDTH):
            rect_x = GRID_OFFSET_X + x * BLOCK_SIZE
            rect_y = GRID_OFFSET_Y + y * BLOCK_SIZE
            pygame.draw.rect(screen, GRAY, (rect_x, rect_y, BLOCK_SIZE, BLOCK_SIZE), 1)
            if grid[y][x]:
                pygame.draw.rect(
                    screen,
                    grid[y][x],
                    (rect_x, rect_y, BLOCK_SIZE, BLOCK_SIZE)
                )

# Function to draw a piece on the screen
def draw_piece(piece, position, color):
    for y, row in enumerate(piece):
        for x, cell in enumerate(row):
            if cell:
                rect_x = position[0] + x * BLOCK_SIZE
                rect_y = position[1] + y * BLOCK_SIZE
                pygame.draw.rect(
                    screen,
                    color,
                    (rect_x, rect_y, BLOCK_SIZE, BLOCK_SIZE)
                )

# Function to check for collisions
def check_collision(piece, position):
    for y, row in enumerate(piece):
        for x, cell in enumerate(row):
            if cell:
                grid_x = (position[0] - GRID_OFFSET_X) // BLOCK_SIZE + x
                grid_y = (position[1] - GRID_OFFSET_Y) // BLOCK_SIZE + y
                if grid_y >= GRID_HEIGHT or grid_x < 0 or grid_x >= GRID_WIDTH or grid[grid_y][grid_x]:
                    return True
    return False

# Function to lock a piece into the grid
def lock_piece(piece, position, color):
    for y, row in enumerate(piece):
        for x, cell in enumerate(row):
            if cell:
                grid_x = (position[0] - GRID_OFFSET_X) // BLOCK_SIZE + x
                grid_y = (position[1] - GRID_OFFSET_Y) // BLOCK_SIZE + y
                grid[grid_y][grid_x] = color

# Function to clear full rows
def clear_rows():
    global grid, score
    new_grid = [row for row in grid if any(cell == 0 for cell in row)]
    cleared_rows = GRID_HEIGHT - len(new_grid)
    grid = [[0 for _ in range(GRID_WIDTH)] for _ in range(cleared_rows)] + new_grid
    score += cleared_rows * 100

# Function to spawn a new piece
def spawn_piece():
    global next_piece, next_color
    current_piece, current_color = next_piece, next_color
    next_piece, next_color = create_piece()
    position = [GRID_OFFSET_X + (GRID_WIDTH // 2 - len(current_piece[0]) // 2) * BLOCK_SIZE, GRID_OFFSET_Y]
    return current_piece, current_color, position

# Function to display the Game Over screen
def game_over_screen():
    """Display the Game Over screen and handle restart or quit."""
    global score
    screen.fill(BLACK)
    font = pygame.font.Font(None, 50)
    text = font.render("GAME OVER", True, WHITE)
    screen.blit(text, (SCREEN_WIDTH // 2 - text.get_width() // 2, SCREEN_HEIGHT // 2 - 100))

    subfont = pygame.font.Font(None, 30)
    final_score_text = subfont.render(f"Final Score: {score}", True, WHITE)
    quit_text = subfont.render("Press Q to Quit", True, WHITE)
    restart_text = subfont.render("Press R to Restart", True, WHITE)
    
    screen.blit(final_score_text, (SCREEN_WIDTH // 2 - final_score_text.get_width() // 2, SCREEN_HEIGHT // 2 - 50))
    screen.blit(quit_text, (SCREEN_WIDTH // 2 - quit_text.get_width() // 2, SCREEN_HEIGHT // 2))
    screen.blit(restart_text, (SCREEN_WIDTH // 2 - restart_text.get_width() // 2, SCREEN_HEIGHT // 2 + 40))

    pygame.display.flip()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    pygame.quit()
                    exit()
                if event.key == pygame.K_r:
                    return True

# Function to draw the next piece preview
def draw_next_piece():
    font = pygame.font.Font(None, 30)
    text = font.render("Next Piece:", True, WHITE)
    screen.blit(text, (600, GRID_OFFSET_Y))
    if next_piece:
        for y, row in enumerate(next_piece):
            for x, cell in enumerate(row):
                if cell:
                    rect_x = 600 + x * BLOCK_SIZE
                    rect_y = GRID_OFFSET_Y + 40 + y * BLOCK_SIZE
                    pygame.draw.rect(
                        screen,
                        next_color,
                        (rect_x, rect_y, BLOCK_SIZE, BLOCK_SIZE)
                    )

# Function to draw the hold piece
def draw_hold_piece(hold_piece, hold_color):
    font = pygame.font.Font(None, 30)
    text = font.render("Hold:", True, WHITE)
    screen.blit(text, (40, GRID_OFFSET_Y))
    if hold_piece:
        for y, row in enumerate(hold_piece):
            for x, cell in enumerate(row):
                if cell:
                    rect_x = 40 + x * BLOCK_SIZE
                    rect_y = GRID_OFFSET_Y + 40 + y * BLOCK_SIZE
                    pygame.draw.rect(
                        screen,
                        hold_color,
                        (rect_x, rect_y, BLOCK_SIZE, BLOCK_SIZE)
                    )

# Function to draw the score
def draw_score():
    font = pygame.font.Font(None, 30)
    text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(text, (600, GRID_OFFSET_Y + 150))

# Function to draw the timer
def draw_timer(elapsed_time):
    font = pygame.font.Font(None, 30)
    text = font.render(f"Time: {elapsed_time}s", True, WHITE)
    screen.blit(text, (600, GRID_OFFSET_Y + 200))

# Function to draw the controls
def draw_controls():
    font = pygame.font.Font(None, 24)
    controls = [
        "L-ARW = Left",
        "R-ARW = Right",
        "UP = Rotate",
        "DWN = Drop",
        "SPC = Hard Drop",
        "P = Pause",
        "C = Hold",
        "Q = Quit"
    ]
    for i, control in enumerate(controls):
        text = font.render(control, True, WHITE)
        # Shifted down by 150 pixels to make room for the Hold piece rendering
        screen.blit(text, (40, GRID_OFFSET_Y + 150 + i * 30))

# Main game loop
def main():
    global grid, score, next_piece, next_color
    start_time = pygame.time.get_ticks()
    running = True
    paused = False
    
    # Hold piece variables
    hold_piece, hold_color = None, None
    can_hold = True
    
    next_piece, next_color = create_piece()
    current_piece, current_color, current_position = spawn_piece()
    fall_speed = 500  # Milliseconds between automatic falls
    last_fall_time = pygame.time.get_ticks()
    
    # Variables to track paused time so the clock freezes properly
    pause_start_time = 0
    total_paused_time = 0

    while running:
        screen.fill(BLACK)
        
        # Calculate frozen timer vs active timer
        current_ticks = pygame.time.get_ticks()
        if paused:
            frozen_ticks = current_ticks - pause_start_time
            elapsed_time = (current_ticks - start_time - total_paused_time - frozen_ticks) // 1000
        else:
            elapsed_time = (current_ticks - start_time - total_paused_time) // 1000

        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:  # Mid-game Quit logic
                    pygame.quit()
                    exit()
                elif event.key == pygame.K_p:  # Toggle pause
                    paused = not paused
                    if paused:
                        pause_start_time = pygame.time.get_ticks()
                    else:
                        total_paused_time += (pygame.time.get_ticks() - pause_start_time)
                        last_fall_time = pygame.time.get_ticks()  # Prevents instant drop when unpausing

                if not paused:
                    if event.key == pygame.K_LEFT:
                        new_position = [current_position[0] - BLOCK_SIZE, current_position[1]]
                        if not check_collision(current_piece, new_position):
                            current_position = new_position
                    elif event.key == pygame.K_RIGHT:
                        new_position = [current_position[0] + BLOCK_SIZE, current_position[1]]
                        if not check_collision(current_piece, new_position):
                            current_position = new_position
                    elif event.key == pygame.K_DOWN:
                        new_position = [current_position[0], current_position[1] + BLOCK_SIZE]
                        if not check_collision(current_piece, new_position):
                            current_position = new_position
                    elif event.key == pygame.K_UP:
                        rotated_piece = rotate_piece(current_piece)
                        if not check_collision(rotated_piece, current_position):
                            current_piece = rotated_piece
                    elif event.key == pygame.K_c:
                        # Hold logic
                        if can_hold:
                            if hold_piece is None:
                                hold_piece, hold_color = current_piece, current_color
                                current_piece, current_color, current_position = spawn_piece()
                            else:
                                temp_piece, temp_color = current_piece, current_color
                                current_piece, current_color = hold_piece, hold_color
                                hold_piece, hold_color = temp_piece, temp_color
                                # Reset position to top exactly like spawn_piece
                                current_position = [GRID_OFFSET_X + (GRID_WIDTH // 2 - len(current_piece[0]) // 2) * BLOCK_SIZE, GRID_OFFSET_Y]
                            can_hold = False
                    elif event.key == pygame.K_SPACE:
                        # Hard drop logic
                        while not check_collision(current_piece, [current_position[0], current_position[1] + BLOCK_SIZE]):
                            current_position[1] += BLOCK_SIZE
                        lock_piece(current_piece, current_position, current_color)
                        clear_rows()
                        current_piece, current_color, current_position = spawn_piece()
                        can_hold = True  # Reset hold allowance
                        if check_collision(current_piece, current_position):
                            if game_over_screen():  # Restart logic
                                grid = [[0 for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]
                                score = 0
                                hold_piece, hold_color = None, None  # Wipe hold piece
                                can_hold = True
                                next_piece, next_color = create_piece()
                                current_piece, current_color, current_position = spawn_piece()
                                start_time = pygame.time.get_ticks()
                                total_paused_time = 0
                                last_fall_time = pygame.time.get_ticks()

        if not paused:
            # Automatic piece fall
            if current_ticks - last_fall_time > fall_speed:
                new_position = [current_position[0], current_position[1] + BLOCK_SIZE]
                if not check_collision(current_piece, new_position):
                    current_position = new_position
                else:
                    lock_piece(current_piece, current_position, current_color)
                    clear_rows()
                    current_piece, current_color, current_position = spawn_piece()
                    can_hold = True  # Reset hold allowance
                    if check_collision(current_piece, current_position):
                        if game_over_screen():  # Restart logic
                            grid = [[0 for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]
                            score = 0
                            hold_piece, hold_color = None, None  # Wipe hold piece
                            can_hold = True
                            next_piece, next_color = create_piece()
                            current_piece, current_color, current_position = spawn_piece()
                            start_time = pygame.time.get_ticks()
                            total_paused_time = 0
                            last_fall_time = pygame.time.get_ticks()
                last_fall_time = current_ticks

        # Draw the grid, current piece, next piece, hold piece, timer, score, and controls
        draw_grid()
        draw_piece(current_piece, current_position, current_color)
        draw_next_piece()
        draw_hold_piece(hold_piece, hold_color)
        draw_score()
        draw_timer(elapsed_time)
        draw_controls()
        
        # Draw "PAUSED" directly over the center of the game if paused
        if paused:
            font = pygame.font.Font(None, 60)
            paused_text = font.render("PAUSED", True, WHITE)
            screen.blit(paused_text, (SCREEN_WIDTH // 2 - paused_text.get_width() // 2, SCREEN_HEIGHT // 2))

        # Update the display
        pygame.display.flip()

        # Control the frame rate
        clock.tick(30)

    pygame.quit()

# Run the game
if __name__ == "__main__":
    main()