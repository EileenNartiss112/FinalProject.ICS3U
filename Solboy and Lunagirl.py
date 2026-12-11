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
GREY = (92, 92, 92)

# Player physics
solboy_x = 30
solboy_y = 550

lunagirl_x = 30
lunagirl_y = 30

player_size = 25

speed = 3
gravity = 0.8
jump_strength = -14
running = True
current_level = 1
game_won = False


# Fonts and Colors
title_font = pygame.font.SysFont("arial", 54, bold=True)
button_font = pygame.font.SysFont("arial", 32)
BG_COLOR = (30, 30, 46)
BTN_COLOR = (70, 130, 180)
BTN_HOVER = (100, 160, 210)
TEXT_COLOR = (255, 255, 255)

# 2. Define Level Buttons (Rectangles + Metadata)
levels = [
    {"label": "Level 1", "level_num": 1, "rect": pygame.Rect(250, 200, 300, 60)},
    {"label": "Level 2", "level_num": 2, "rect": pygame.Rect(250, 290, 300, 60)},
    {"label": "Level 3", "level_num": 3, "rect": pygame.Rect(250, 380, 300, 60)},
]
back_button = pygame.Rect(20, 20, 120, 45)

# 3. Game State Variables
game_state = "HOME"  # Can be "HOME" or "PLAYING"
current_level = None

def draw_button(rect, text, mouse_pos):
    # Change color if mouse is hovering over the button
    color = BTN_HOVER if rect.collidepoint(mouse_pos) else BTN_COLOR
    pygame.draw.rect(screen, color, rect, border_radius=10)
    
    # Center the text inside the button
    text_surf = button_font.render(text, True, TEXT_COLOR)
    text_rect = text_surf.get_rect(center=rect.center)
    screen.blit(text_surf, text_rect)

def check_collision(solboy_rect, wall_list):
    for wall in wall_list:
        if solboy_rect.colliderect(wall):
            return True
    return False

def check_collision(lunagirl_rect, wall_list):
    for wall in wall_list:
        if lunagirl_rect.colliderect(wall):
            return True
    return False

# Walls
def create_walls(level_num):

    """Creates and returns a list of wall rectangles for an 800x600 level"""

    walls = [

        # Outer border walls
        pygame.Rect(0, 0, WIDTH, 20),
        pygame.Rect(0, HEIGHT - 20, WIDTH, 20),
        pygame.Rect(0, 0, 20, HEIGHT),
        pygame.Rect(WIDTH - 20, 0, 20, HEIGHT),

    ]

    #Maze walls change depending on the level 

    if level_num == 1:
        walls.append(pygame.Rect(20, 470, 620, 20))    # Tier 1 (gap on right)
        walls.append(pygame.Rect(160, 360, 620, 20))   # Tier 2 (gap on left)
        walls.append(pygame.Rect(20, 250, 600, 20))    # Tier 3 (gap on right)
        walls.append(pygame.Rect(200, 140, 580, 20))   # Top Exit Tier (gap on left)

    elif level_num == 2:
        walls.append(pygame.Rect(20, 470, 280, 20))    # Tier 1 Left
        walls.append(pygame.Rect(500, 470, 280, 20))   # Tier 1 Right
        walls.append(pygame.Rect(240, 360, 320, 20))   # Tier 2 Center Bridge
        walls.append(pygame.Rect(20, 250, 280, 20))    # Tier 3 Left
        walls.append(pygame.Rect(500, 250, 280, 20))   # Tier 3 Right
        walls.append(pygame.Rect(220, 140, 360, 20))   # Top Center Exit Platform

    return walls


while running:
    keys = pygame.key.get_pressed()
    mouse_pos = pygame.mouse.get_pos()
    
    # --- EVENT HANDLING ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
            
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:  # Left click
            if game_state == "HOME":
                for lvl in levels:
                    if lvl["rect"].collidepoint(mouse_pos):
                        current_level = lvl["level_num"]
                        game_state = "PLAYING"
                        
            elif game_state == "PLAYING":
                if back_button.collidepoint(mouse_pos):
                    game_state = "HOME"
                    current_level = None


    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if game_state == "HOME":
        # Draw Title
        title_surf = title_font.render("SELECT A LEVEL", True, TEXT_COLOR)
        title_rect = title_surf.get_rect(center=(WIDTH // 2, 100))
        screen.blit(title_surf, title_rect)
        
        # Draw Level Buttons
        for lvl in levels:
            draw_button(lvl["rect"], lvl["label"], mouse_pos)
            
    elif game_state == "PLAYING":
        # Placeholder for your actual level logic
        draw_button(back_button, "< Back", mouse_pos)
        
        lvl_text = title_font.render(f"Playing Level {current_level}!", True, TEXT_COLOR)
        lvl_rect = lvl_text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
        screen.blit(lvl_text, lvl_rect)
        
        # Add level-specific logic here:
        if current_level == 1:
            active_walls = walls1
    #elif current_level == 2:
        #active_walls = walls2
    #elif current_level == 3:
        #active_walls = walls3

    # Make background
        screen.fill(WHITE) 
        if game_won == False:
            if keys[pygame.K_LEFT]:
                solboy_x -= speed
                solboy_rect = pygame.Rect(solboy_x, solboy_y, player_size, player_size)
                if check_collision(solboy_rect, active_walls):
                    solboy_x += speed

        if keys[pygame.K_RIGHT]:
            solboy_x += speed
            solboy_rect = pygame.Rect(solboy_x, solboy_y, player_size, player_size)
            if check_collision(solboy_rect, active_walls):
                solboy_x -= speed

        if keys[pygame.K_UP]:
            solboy_y -= speed
            solboy_rect = pygame.Rect(solboy_x, solboy_y, player_size, player_size)
            if check_collision(solboy_rect, active_walls):
                solboy_y += speed

        if keys[pygame.K_DOWN]:
            solboy_y += speed
            solboy_rect = pygame.Rect(solboy_x, solboy_y, player_size, player_size)
            if check_collision(solboy_rect, active_walls):
                solboy_y -= speed

        if solboy_x < 0:
            solboy_x = 0
        elif solboy_x > WIDTH - player_size:
            solboy_x = WIDTH - player_size

        if solboy_y < 0:
            solboy_y = 0
        elif solboy_y > HEIGHT - player_size:
            solboy_y = HEIGHT - player_size

        solboy_rect = pygame.Rect(solboy_x, solboy_y, player_size, player_size)
        

        #Draw 
        for wall in active_walls:
            pygame.draw.rect(screen, GREY, wall)

        solboy_rect = pygame.Rect(solboy_x, solboy_y, player_size, player_size)
        pygame.draw.rect(screen, ORANGE, solboy_rect)


    # Update the display
    pygame.display.flip()

    # Limit the game to 60 FPS
    clock.tick(60)


# Close Pygame
pygame.quit()
