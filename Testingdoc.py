import sys
import pygame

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
ORANGE = (255, 107, 0)
ELECTRIC_PURPLE = (157, 0, 255)
GREY = (92, 92, 92)
BG_COLOR = (30, 30, 46)
BTN_COLOR = (70, 130, 180)
BTN_HOVER = (100, 160, 210)
TEXT_COLOR = (255, 255, 255)

# Fonts
title_font = pygame.font.SysFont("arial", 54, bold=True)
button_font = pygame.font.SysFont("arial", 32)

# Player physics & state
player_size = 25
speed = 4
gravity = 0.8
jump_strength = -14

# Solboy variables
solboy_x = 30
solboy_y = 550
solboy_vel_y = 0
solboy_on_ground = False

# Jump Cooldown Settings
jump_cooldown = 50  
solboy_last_jump = 0
lunagirl_last_jump = 0

# Lunagirl variables 
lunagirl_x = 100
lunagirl_y = 550
lunagirl_vel_y = 0
lunagirl_on_ground = False


running = True
game_won = False

# Define Level Buttons
levels = [
    {"label": "Level 1", "level_num": 1, "rect": pygame.Rect(250, 200, 300, 60)},
    {"label": "Level 2", "level_num": 2, "rect": pygame.Rect(250, 290, 300, 60)},
    {"label": "Level 3", "level_num": 3, "rect": pygame.Rect(250, 380, 300, 60)},
]
back_button = pygame.Rect(20, 20, 120, 45)

# Game State Variables
game_state = "HOME"
current_level = 1

def draw_button(rect, text, mouse_pos):
    color = BTN_HOVER if rect.collidepoint(mouse_pos) else BTN_COLOR
    pygame.draw.rect(screen, color, rect, border_radius=10)
    text_surf = button_font.render(text, True, TEXT_COLOR)
    text_rect = text_surf.get_rect(center=rect.center)
    screen.blit(text_surf, text_rect)

# Returns the specific wall hit (or None) so we can snap the player to its edge
def get_hit_wall(player_rect, wall_list):
    for wall in wall_list:
        if player_rect.colliderect(wall):
            return wall
    return None

def reset_players():
    global solboy_x, solboy_y, solboy_vel_y, solboy_on_ground
    solboy_x = 30
    solboy_y = 550
    solboy_vel_y = 0
    solboy_on_ground = False
    solboy_last_jump = 0
    global lunagirl_x, lunagirl_y, lunagirl_vel_y, lunagirl_on_ground
    lunagirl_x = 30
    lunagirl_y = 550
    lunagirl_vel_y = 0
    lunagirl_on_ground = False
    lunagirl_last_jump = 0
    


# Walls
walls1 = [
    # Outer border walls
    pygame.Rect(0, 0, WIDTH, 20),
    pygame.Rect(0, HEIGHT - 20, WIDTH, 20),
    pygame.Rect(0, 0, 20, HEIGHT),
    pygame.Rect(WIDTH - 20, 0, 20, HEIGHT),
    # Platforms
    pygame.Rect(20, 470, 620, 20),
    pygame.Rect(160, 360, 620, 20),   
    pygame.Rect(20, 250, 600, 20),   
    pygame.Rect(200, 140, 580, 20),  
]



while running:
    keys = pygame.key.get_pressed()
    mouse_pos = pygame.mouse.get_pos()
    
    # --- 1. EVENT HANDLING ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if game_state == "HOME":
                for lvl in levels:
                    if lvl["rect"].collidepoint(mouse_pos):
                        current_level = lvl["level_num"]
                        reset_players()
                        game_state = "PLAYING"
                        
            elif game_state == "PLAYING":
                if back_button.collidepoint(mouse_pos):
                    game_state = "HOME"
                    current_level = None

    # --- 2. GAME LOGIC & DRAWING ---
    if game_state == "HOME":
        screen.fill(BG_COLOR)
        
        title_surf = title_font.render("SELECT A LEVEL", True, TEXT_COLOR)
        title_rect = title_surf.get_rect(center=(WIDTH // 2, 100))
        screen.blit(title_surf, title_rect)
        
        for lvl in levels:
            draw_button(lvl["rect"], lvl["label"], mouse_pos)
            
    elif game_state == "PLAYING":
        if current_level == 1:
            active_walls = walls1

        if not game_won:
            # --- HORIZONTAL MOVEMENT ---
            if keys[pygame.K_LEFT]:
                solboy_x -= speed
                solboy_rect = pygame.Rect(solboy_x, solboy_y, player_size, player_size)
                hit_wall = get_hit_wall(solboy_rect, active_walls)
                if hit_wall:
                    solboy_x = hit_wall.right  # Snap to right edge of wall

            if keys[pygame.K_RIGHT]:
                solboy_x += speed
                solboy_rect = pygame.Rect(solboy_x, solboy_y, player_size, player_size)
                hit_wall = get_hit_wall(solboy_rect, active_walls)
                if hit_wall:
                    solboy_x = hit_wall.left - player_size  # Snap to left edge of wall

            # --- JUMPING & GRAVITY ---
            current_time = pygame.time.get_ticks()

            # Jump only if UP is pressed, on ground, AND cooldown timer has expired
            if (
                keys[pygame.K_UP]
                and solboy_on_ground
                and current_time - solboy_last_jump >= jump_cooldown
            ):
                solboy_vel_y = jump_strength
                solboy_on_ground = False
                solboy_last_jump = current_time  # Reset the timer

            # Apply gravity every frame
            solboy_vel_y += gravity
            solboy_y += solboy_vel_y

            # Assume airborne until vertical collision proves otherwise
            solboy_on_ground = False
            solboy_rect = pygame.Rect(solboy_x, solboy_y, player_size, player_size)
            hit_wall = get_hit_wall(solboy_rect, active_walls)

            if hit_wall:
                if solboy_vel_y > 0:  # Falling down -> Landed on top of a platform
                    solboy_y = hit_wall.top - player_size
                    solboy_vel_y = 0
                    solboy_on_ground = True
                elif solboy_vel_y < 0:  # Jumping up -> Hit head on bottom of a platform
                    solboy_y = hit_wall.bottom
                    solboy_vel_y = 0


            # --- HORIZONTAL MOVEMENT ---
            if keys[pygame.K_a]:
                lunagirl_x -= speed
                lunagirl_rect = pygame.Rect(lunagirl_x, lunagirl_y, player_size, player_size)
                hit_wall = get_hit_wall(lunagirl_rect, active_walls)
                if hit_wall:
                    lunagirl_x = hit_wall.right  # Snap to right edge of wall
            
            if keys[pygame.K_d]:
                lunagirl_x += speed
                lunagirl_rect = pygame.Rect(lunagirl_x, lunagirl_y, player_size, player_size)
                hit_wall = get_hit_wall(lunagirl_rect, active_walls)
                if hit_wall:
                    lunagirl_x = hit_wall.left - player_size  # Snap to left edge of wall
            
            # --- JUMPING & GRAVITY ---
            current_time = pygame.time.get_ticks()
            # Jump only if W is pressed, on ground, AND cooldown timer has expired
            if (
                keys[pygame.K_w]
                and lunagirl_on_ground
                and current_time - lunagirl_last_jump >= jump_cooldown
            ):
                lunagirl_vel_y = jump_strength
                lunagirl_on_ground = False
                lunagirl_last_jump = current_time  # Reset the timer
            
                # Apply gravity every frame
                lunagirl_vel_y += gravity
                lunagirl_y += lunagirl_vel_y
            
                # Assume airborne until vertical collision proves otherwise
                lunagirl_on_ground = False
                lunagirl_rect = pygame.Rect(lunagirl_x, lunagirl_y, player_size, player_size)
                hit_wall = get_hit_wall(lunagirl_rect, active_walls)
            
                if hit_wall:
                    if lunagirl_vel_y > 0:  # Falling down -> Landed on top of a platform
                        lunagirl_y = hit_wall.top - player_size
                        lunagirl_vel_y = 0
                        lunagirl_on_ground = True
                    elif lunagirl_vel_y < 0:  # Jumping up -> Hit head on bottom of a platform
                        lunagirl_y = hit_wall.bottom
                        lunagirl_vel_y = 0

        # --- DRAWING ---
        screen.fill(WHITE)

        for wall in active_walls:
            pygame.draw.rect(screen, GREY, wall)

        solboy_rect = pygame.Rect(solboy_x, solboy_y, player_size, player_size)
        pygame.draw.rect(screen, ORANGE, solboy_rect)

        lunagirl_rect = pygame.Rect(lunagirl_x, lunagirl_y, player_size, player_size)
        pygame.draw.rect(screen, ELECTRIC_PURPLE,lunagirl_rect)


        # Draw UI on top of the level so it isn't hidden
        draw_button(back_button, "< Back", mouse_pos)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()