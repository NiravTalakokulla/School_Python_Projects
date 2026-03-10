import pygame
import sys
import random

pygame.init()

WIDTH, HEIGHT = 1000, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tag Game")

clock = pygame.time.Clock()
COUNTDOWN_EVENT = pygame.USEREVENT + 1
pygame.time.set_timer(COUNTDOWN_EVENT, 1000)



counter = 90
level_num = 0

# background
background_1 = pygame.transform.scale(pygame.image.load("assets/background_1.png").convert(), (WIDTH, HEIGHT))
background_2 = pygame.transform.scale(pygame.image.load("assets/background_2.png").convert(), (WIDTH, HEIGHT))
background_3 = pygame.transform.scale(pygame.image.load("assets/background_3.png").convert(), (WIDTH, HEIGHT))
background_4 = pygame.transform.scale(pygame.image.load("assets/background_4.png").convert(), (WIDTH, HEIGHT))
background_5 = pygame.transform.scale(pygame.image.load("assets/background_5.png").convert(), (WIDTH, HEIGHT))
background_6 = pygame.transform.scale(pygame.image.load("assets/background_6.png").convert(), (WIDTH, HEIGHT))
background_7 = pygame.transform.scale(pygame.image.load("assets/background_7.png").convert(), (WIDTH, HEIGHT))
background_8 = pygame.transform.scale(pygame.image.load("assets/background_8.png").convert(), (WIDTH, HEIGHT))
background_9 = pygame.transform.scale(pygame.image.load("assets/background_9.png").convert(), (WIDTH, HEIGHT))

# background display list
backgrounds = [
    None,
    background_1,
    background_2,
    background_3,
    background_4,
    background_5,
    background_6,
    background_7,
    background_8,
    background_9
]

# timer
max_level_timer = 0  # counts down when level 9 is reached

WHITE = (255, 255, 255)
BLACK = (0,0,0)
BG = (240, 240, 240)

tag_cooldown = 0

# Players
player_1 = pygame.Rect(200, 200, 50, 50)
player_1_speed = 7
player_2 = pygame.Rect(250, 200, 50, 50)
player_2_speed = 7

# player images
player_1_img = pygame.image.load("assets/red.png").convert_alpha()
player_1_img = pygame.transform.scale(player_1_img, (50, 50))

player_2_img = pygame.image.load("assets/blue.png").convert_alpha()
player_2_img = pygame.transform.scale(player_2_img, (50, 50))

font = pygame.font.SysFont(None,36)
my_font = pygame.font.SysFont(None,50)

# obstacle code
obstacles = [pygame.Rect(random.randint(0,WIDTH), random.randint(0,650), 25, 90),
             pygame.Rect(random.randint(0,WIDTH), random.randint(0,650), 25, 80),
             pygame.Rect(random.randint(0,WIDTH), random.randint(0,650), 25, 25),
             pygame.Rect(random.randint(0,WIDTH), random.randint(0,650), 25, 90),
             pygame.Rect(random.randint(0,WIDTH), random.randint(0,650), 25, 80),
             pygame.Rect(random.randint(0,WIDTH), random.randint(0,650), 25, 25),
             pygame.Rect(random.randint(0,WIDTH), random.randint(0,650), 25, 90),
             pygame.Rect(random.randint(0,WIDTH), random.randint(0,650), 25, 80),
             pygame.Rect(random.randint(0,WIDTH), random.randint(0,650), 25, 25)]

# Random IT selection
it_man = ""
it_list = [-1, 1]
it_val_choice = random.choice(it_list)

if it_val_choice == 1:
    it_man = "player 1"
elif it_val_choice == -1:
    it_man = "player 2"

player1_is_it = True
player2_is_it = False

# Text display
def display_message(message, color, y_position):
    text_surface = font.render(message, True, color)
    text_rect = text_surface.get_rect()
    text_rect.midtop = (WIDTH // 2, y_position)
    screen.blit(text_surface, text_rect)

display_msg_color = BLACK

running = True

# game loop
while running:
    dt = clock.tick(90)/1000.0

    # background
    if level_num >= 1 and level_num <= 9:
        screen.blit(backgrounds[level_num], (0, 0))
    else:
        screen.fill(BG)

    # events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == COUNTDOWN_EVENT:
            if counter > 0:
                counter -= 1
            else:
                pygame.time.set_timer(COUNTDOWN_EVENT, 0)

    # movement
    keys = pygame.key.get_pressed()

    # Player 1
    if keys[pygame.K_LEFT]:
        player_1.x -= player_1_speed
    if keys[pygame.K_RIGHT]:
        player_1.x += player_1_speed
    if keys[pygame.K_UP]:
        player_1.y -= player_1_speed
    if keys[pygame.K_DOWN]:
        player_1.y += player_1_speed

    # Player 2
    if keys[pygame.K_a]:
        player_2.x -= player_2_speed
    if keys[pygame.K_d]:
        player_2.x += player_2_speed
    if keys[pygame.K_w]:
        player_2.y -= player_2_speed
    if keys[pygame.K_s]:
        player_2.y += player_2_speed

    # Cooldown
    if tag_cooldown > 0:
        tag_cooldown -= dt

    # Tagging logic
    if player_1.colliderect(player_2) and tag_cooldown <= 0:
        player1_is_it, player2_is_it = player2_is_it, player1_is_it
        tag_cooldown = 0.5
        level_num += 1
        level_num = min(level_num, 9)
        if level_num == 9:
            max_level_timer = 1

    # level up logic
    for i in range(level_num):
        pygame.draw.rect(screen, BLACK, obstacles[i])

        if level_num == 9 and max_level_timer > 0:
            msg = font.render("MAX LEVEL 9!", True, (255, 0, 0))
            rect = msg.get_rect(center=(WIDTH//2, 100))
            screen.blit(msg, rect)
            max_level_timer -= dt

    # speed boost logic for it
    player_1_speed = 9.5 if player1_is_it else 8.5
    player_2_speed = 9.5 if player2_is_it else 8.5

    # obstacle collisions
    for obstacle in obstacles:
        if player_2.colliderect(obstacle):
            if abs(player_2.right - obstacle.left) < 20:
                player_2.right = obstacle.left
            elif abs(player_2.left - obstacle.right) < 20:
                player_2.left = obstacle.right
            elif abs(player_2.bottom - obstacle.top) < 20:
                player_2.bottom = obstacle.top
            elif abs(player_2.top - obstacle.bottom) < 20:
                player_2.top = obstacle.bottom

        if player_1.colliderect(obstacle):
            if abs(player_1.right - obstacle.left) < 20:
                player_1.right = obstacle.left
            elif abs(player_1.left - obstacle.right) < 20:
                player_1.left = obstacle.right
            elif abs(player_1.bottom - obstacle.top) < 20:
                player_1.bottom = obstacle.top
            elif abs(player_1.top - obstacle.bottom) < 20:
                player_1.top = obstacle.bottom

    # Boundaries for players
    player_1.clamp_ip(screen.get_rect())
    player_2.clamp_ip(screen.get_rect())

    it_name = "RED" if player1_is_it else "BLUE"

    # draw players with images
    screen.blit(player_1_img, (player_1.x, player_1.y))
    screen.blit(player_2_img, (player_2.x, player_2.y))

    # Timer
    text = font.render(str(counter), True, BLACK)
    screen.blit(text, (20, 20))

    display_message(f"IT: {it_name}", display_msg_color, 10)

    
    if level_num == 0:
        display_msg_color == BLACK
    elif level_num == 1:
        display_msg_color = BLACK
    elif level_num ==2:
        display_msg_color = WHITE
    elif level_num == 3:
        display_msg_color =BLACK
    elif level_num == 4:
        display_msg_color == BLACK
    elif level_num == 5:
        display_msg_color == BLACK
    elif level_num == 6:
        display_msg_color == BLACK
    elif level_num == 7:
        display_msg_color == BLACK
    elif level_num == 8:
        display_msg_color == BLACK
    elif level_num == 9:
        display_msg_color == BLACK

    if counter == 0:
        BG = BLACK
        if it_name == "RED":
            display_msg_color = (255, 0, 0)
        elif it_name == "BLUE":
            display_msg_color = (0, 0, 255)

        display_message(f"{it_name} Loses!", display_msg_color, HEIGHT // 2 - 50)
        BG = BLACK
        player_1.topleft = (-10000, 10000)
        player_2.topleft = (-10000, -10000)

    # Max level display
    if level_num == 9 and max_level_timer > 0:
        display_message("MAX LEVEL 9!", BLACK, 50)
    else:
        display_message(f"Level {level_num}", BLACK, 50)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()
