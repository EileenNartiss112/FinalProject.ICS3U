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
GREEN = (0, 200, 0)

# Fonts
title_font = pygame.font.SysFont("arial", 54, bold=True)
button_font = pygame.font.SysFont("arial", 32)

# Player physics & state
player_img = pygame.image.load("Solboy(standing).png").convert_alpha()
player_rect = player_img.get_rect(center=(400, 300)) # Start in the middle
player_size = 25
speed = 5
gravity = 1.2
jump_strength = -17

# Solboy variables
solboy_x = 30
solboy_y = 550
solboy_vel_y = 0
solboy_on_ground = False

# Lunagirl variables
lunagirl_x = 80
lunagirl_y = 550
lunagirl_vel_y = 0
lunagirl_on_ground = False

running = True
game_won = False

# Transition variables (for smooth level changes)
transitioning = False
transition_alpha = 0
transition_dir = 0  # 1 = fading out, -1 = fading in
fade_speed = 8      # Lower = slower fade, Higher = faster fade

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

    global lunagirl_x, lunagirl_y, lunagirl_vel_y, lunagirl_on_ground
    lunagirl_x = 80
    lunagirl_y = 550
    lunagirl_vel_y = 0
    lunagirl_on_ground = False


# Outer border shared by all levels
border_walls = [
    pygame.Rect(0, 0, WIDTH, 20),
    pygame.Rect(0, HEIGHT - 20, WIDTH, 20),
    pygame.Rect(0, 0, 20, HEIGHT),
    pygame.Rect(WIDTH - 20, 0, 20, HEIGHT),
]

# Level Data: Walls + Doors for each level
level_data = {
    1: {
        "walls": border_walls + [
            pygame.Rect(20, 470, 620, 20),
            pygame.Rect(160, 360, 620, 20),
            pygame.Rect(20, 250, 600, 20),
            pygame.Rect(200, 140, 580, 20),
        ],
        "sol_door": pygame.Rect(680, 90, 35, 50),
        "luna_door": pygame.Rect(730, 90, 35, 50),
    },
    2: {
        "walls": border_walls + [
            pygame.Rect(140, 480, 640, 20),
            pygame.Rect(20, 370, 250, 20),
            pygame.Rect(350, 370, 250, 20),
            pygame.Rect(180, 260, 600, 20),
            pygame.Rect(20, 150, 420, 20),
        ],
        "sol_door": pygame.Rect(40, 100, 35, 50),
        "luna_door": pygame.Rect(90, 100, 35, 50),
    },
    3: {
        "walls": border_walls + [
            pygame.Rect(20, 480, 200, 20),
            pygame.Rect(300, 420, 200, 20),
            pygame.Rect(580, 360, 200, 20),
            pygame.Rect(300, 280, 200, 20),
            pygame.Rect(20, 210, 200, 20),
            pygame.Rect(280, 130, 240, 20),
        ],
        "sol_door": pygame.Rect(340, 80, 35, 50),
        "luna_door": pygame.Rect(425, 80, 35, 50),
    },
}

while running:
    keys = pygame.key.get_pressed()
    mouse_pos = pygame.mouse.get_pos()

    # --- 1. EVENT HANDLING ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Single-press jumping using KEYDOWN (prevents holding key to double-jump)
        if event.type == pygame.KEYDOWN and game_state == "PLAYING" and not game_won and not transitioning:
            if event.key == pygame.K_UP and solboy_on_ground:
                solboy_vel_y = jump_strength
                solboy_on_ground = False

            if event.key == pygame.K_w and lunagirl_on_ground:
                lunagirl_vel_y = jump_strength
                lunagirl_on_ground = False

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if game_state == "HOME":
                for lvl in levels:
                    if lvl["rect"].collidepoint(mouse_pos):
                        current_level = lvl["level_num"]
                        game_won = False
                        transitioning = False
                        transition_alpha = 0
                        reset_players()
                        game_state = "PLAYING"

            elif game_state == "PLAYING":
                if back_button.collidepoint(mouse_pos):
                    game_state = "HOME"
                    game_won = False
                    transitioning = False
                    transition_alpha = 0

    # --- 2. GAME LOGIC & DRAWING ---
    if game_state == "HOME":
        screen.fill(BG_COLOR)

        title_surf = title_font.render("SELECT A LEVEL", True, TEXT_COLOR)
        title_rect = title_surf.get_rect(center=(WIDTH // 2, 100))
        screen.blit(title_surf, title_rect)

        for lvl in levels:
            draw_button(lvl["rect"], lvl["label"], mouse_pos)

    elif game_state == "PLAYING":
        active_walls = level_data[current_level]["walls"]
        sol_door = level_data[current_level]["sol_door"]
        luna_door = level_data[current_level]["luna_door"]

        sol_at_door = False
        luna_at_door = False

        # Pause movement during win screen or level transition
        if not game_won and not transitioning:
            # --- SOLBOY HORIZONTAL MOVEMENT ---
            if keys[pygame.K_LEFT]:
                solboy_x -= speed
                solboy_rect = pygame.Rect(solboy_x, solboy_y, player_size, player_size)
                screen.blit(player_img,solboy_rect)
                hit_wall = get_hit_wall(solboy_rect, active_walls)
                if hit_wall:
                    solboy_x = hit_wall.right

            if keys[pygame.K_RIGHT]:
                solboy_x += speed
                solboy_rect = pygame.Rect(solboy_x, solboy_y, player_size, player_size)
                hit_wall = get_hit_wall(solboy_rect, active_walls)
                if hit_wall:
                    solboy_x = hit_wall.left - player_size

            # --- SOLBOY GRAVITY ---
            solboy_vel_y += gravity
            solboy_y += solboy_vel_y

            solboy_on_ground = False
            solboy_rect = pygame.Rect(solboy_x, solboy_y, player_size, player_size)
            hit_wall = get_hit_wall(solboy_rect, active_walls)

            if hit_wall:
                if solboy_vel_y > 0:
                    solboy_y = hit_wall.top - player_size
                    solboy_vel_y = 0
                    solboy_on_ground = True
                elif solboy_vel_y < 0:
                    solboy_y = hit_wall.bottom
                    solboy_vel_y = 0

            # --- LUNAGIRL HORIZONTAL MOVEMENT ---
            if keys[pygame.K_a]:
                lunagirl_x -= speed
                lunagirl_rect = pygame.Rect(lunagirl_x, lunagirl_y, player_size, player_size)
                hit_wall = get_hit_wall(lunagirl_rect, active_walls)
                if hit_wall:
                    lunagirl_x = hit_wall.right

            if keys[pygame.K_d]:
                lunagirl_x += speed
                lunagirl_rect = pygame.Rect(lunagirl_x, lunagirl_y, player_size, player_size)
                hit_wall = get_hit_wall(lunagirl_rect, active_walls)
                if hit_wall:
                    lunagirl_x = hit_wall.left - player_size

            # --- LUNAGIRL GRAVITY ---
            lunagirl_vel_y += gravity
            lunagirl_y += lunagirl_vel_y

            lunagirl_on_ground = False
            lunagirl_rect = pygame.Rect(lunagirl_x, lunagirl_y, player_size, player_size)
            hit_wall = get_hit_wall(lunagirl_rect, active_walls)

            if hit_wall:
                if lunagirl_vel_y > 0:
                    lunagirl_y = hit_wall.top - player_size
                    lunagirl_vel_y = 0
                    lunagirl_on_ground = True
                elif lunagirl_vel_y < 0:
                    lunagirl_y = hit_wall.bottom
                    lunagirl_vel_y = 0

            # --- CHECK DOOR COLLISION ---
            solboy_rect = pygame.Rect(solboy_x, solboy_y, player_size, player_size)
            lunagirl_rect = pygame.Rect(lunagirl_x, lunagirl_y, player_size, player_size)

            sol_at_door = solboy_rect.colliderect(sol_door)
            luna_at_door = lunagirl_rect.colliderect(luna_door)

            if sol_at_door and luna_at_door:
                if current_level < len(level_data):
                    # Start smooth fade transition instead of instant snap
                    transitioning = True
                    transition_dir = 1
                else:
                    game_won = True

        # --- HANDLE FADE TRANSITION ---
        if transitioning:
            transition_alpha += fade_speed * transition_dir

            if transition_dir == 1 and transition_alpha >= 255:
                # Screen is fully dark: switch level now and start fading back in
                transition_alpha = 255
                current_level += 1
                reset_players()
                transition_dir = -1

            elif transition_dir == -1 and transition_alpha <= 0:
                # Fade-in finished: resume gameplay
                transition_alpha = 0
                transitioning = False
                transition_dir = 0

        # --- DRAWING ---
        screen.fill(WHITE)

        # Draw Walls
        for wall in active_walls:
            pygame.draw.rect(screen, GREY, wall)

        # Draw Doors (outline turns green when the matching player is standing in it)
        pygame.draw.rect(screen, ORANGE, sol_door)
        pygame.draw.rect(screen, GREEN if sol_at_door else BLACK, sol_door, 3)

        pygame.draw.rect(screen, ELECTRIC_PURPLE, luna_door)
        pygame.draw.rect(screen, GREEN if luna_at_door else BLACK, luna_door, 3)

        # Draw Players
        solboy_rect = pygame.Rect(round(solboy_x), round(solboy_y), player_size, player_size)
        pygame.draw.rect(screen, ORANGE, solboy_rect)

        lunagirl_rect = pygame.Rect(round(lunagirl_x), round(lunagirl_y), player_size, player_size)
        pygame.draw.rect(screen, ELECTRIC_PURPLE, lunagirl_rect)

        # Draw Transition Fade Overlay
        if transitioning or transition_alpha > 0:
            fade_surf = pygame.Surface((WIDTH, HEIGHT))
            fade_surf.fill(BG_COLOR)
            fade_surf.set_alpha(transition_alpha)
            screen.blit(fade_surf, (0, 0))
        if transition_alpha > 150:
            msg_surf = title_font.render(f"LEVEL {current_level}", True, TEXT_COLOR)
            msg_rect = msg_surf.get_rect(center=(WIDTH // 2, HEIGHT // 2))
            screen.blit(msg_surf, msg_rect)

        # Draw UI on top of the level so it isn't hidden
        draw_button(back_button, "< Back", mouse_pos)
        lvl_surf = button_font.render(f"Level {current_level}", True, BLACK)
        screen.blit(lvl_surf, (WIDTH - 130, 25))


    # Show Win Screen when all levels are cleared
        if game_won:
            overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 150))
            screen.blit(overlay, (0, 0))
            win_surf = title_font.render("YOU WIN!", True, GREEN)
            win_rect = win_surf.get_rect(center=(WIDTH // 2, HEIGHT // 2))
            screen.blit(win_surf, win_rect)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()
