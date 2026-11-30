import sys, pygame

pygame.init()

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

solboy_x = 30
solboy_y = 30

lunagirl_x = 30
lunagirl_y = 30

player_size = 25

speed = 3
gravity = 0.8
jump_strength = -14

#colors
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


screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("2 player game")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 48)





