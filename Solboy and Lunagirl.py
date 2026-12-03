import sys, pygame

# Initialize Pygame
pygame.init()


# Screen & Grid Settings
WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("2 player game")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 48)

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
YELLOW = (255, 215, 0)
ORANGE = (255, 107, 0)
MIDNIGHT_BLUE = (25, 25, 112)
PURPLE = (75, 0, 130)
SKY_BLUE = (165, 216, 255)
ELECTRIC_PURPLE = (157, 0, 255)
YELLOW_ORANGE = (255, 191, 64)
BLACK_BLUE = (0, 0, 120)
TEAL_GREEN = (0, 212, 120)

# Player physics
solboy_x = 30
solboy_y = 30

lunagirl_x = 30
lunagirl_y = 30

player_size = 25

speed = 3
gravity = 0.8
jump_strength = -14
running = True
current_level = 1

# Walls
walls1 = [

    # Outer border walls
    pygame.Rect(0, 0, WIDTH, 20),
    pygame.Rect(0, HEIGHT - 20, WIDTH, 20),
    pygame.Rect(0, 0, 20, HEIGHT),
    pygame.Rect(WIDTH - 20, 0, 20, HEIGHT),

]

walls2 =[
    pygame.Rect(20, 470, 620, 20),    # Tier 1 (gap on right)
    pygame.Rect(160, 360, 620, 20),   # Tier 2 (gap on left)
    pygame.Rect(20, 250, 600, 20),   # Tier 3 (gap on right)
    pygame.Rect(200, 140, 580, 20)  # Top Exit Tier (gap on left)
]

walls3 = [
    pygame.Rect(20, 470, 280, 20),    # Tier 1 Left
    pygame.Rect(500, 470, 280, 20),   # Tier 1 Right
    pygame.Rect(240, 360, 320, 20),   # Tier 2 Center Bridge
    pygame.Rect(20, 250, 280, 20),   # Tier 3 Left
    pygame.Rect(500, 250, 280, 20),   # Tier 3 Right
    pygame.Rect(220, 140, 360, 20),   # Top Center Exit Platform
]
   




while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if current_level == 1:
        active_walls = walls1
    elif current_level == 2:
        active_walls = walls2
    elif current_level == 3:
        active_walls = walls3

    # Make background
    screen.fill(WHITE)

    for i in walls1:
        pygame.draw.rect(screen, PURPLE, i)

    for i in walls2:
            pygame.draw.rect(screen, PURPLE, i)

    for i in walls3:
        pygame.draw.rect(screen, PURPLE, i)

    # Update the display
    pygame.display.flip()

    # Limit the game to 60 FPS
    clock.tick(60)


# Close Pygame
pygame.quit()
