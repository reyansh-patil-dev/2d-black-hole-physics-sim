import pygame
import sys
import random

# 1. Start the game engine and build the window
pygame.init()
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
pygame.font.init()
game_font = pygame.font.Font(None, 36)
screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("My Future Black Hole Simulation")

# 2. Colors (Red, Green, Blue) from 0 to 255
SPACE_BLACK = (10, 10, 15)
TRUE_BLACK = (0, 0, 0)
STAR_WHITE = (255, 255, 255)
EVENT_HORIZON_GOLD = (235, 208, 23)
AST_GRAY = (100, 100, 100)
EXPLOSION = (255, 100, 0)

collisions = 0
death_bh = 0
star_captured = False
game_started = False
lose_game = False
win_game = False

font = pygame.font.Font(None, 50)

random_ast = False

star_x = 400
star_y = 150

star_history = []
comet_trail = []
COMET_TRAIL_COLOUR = (250, 250, 250)

# Variables to track the position of our "star"
star_vx = random.choice([-10, 10])
star_vy = 0
star_thrust = 0.10

# Gravitational Planet
planet_x = 400
planet_y = 300

PLANET_PURPLE = (150, 50, 255)

ast_x = 100
ast_y = 100
ast_vx = 2  # if not random_ast else random.randint(3, 7)
ast_vy = 2
ast_radius = 10

collisions = 9
trail_mode = "circle"

# 3. The Master Loop (Just like your guessing game, this keeps things running!)
while True:
    # Look for events (like clicking the close window button)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN and event.key == pygame.K_g:
            game_started = True
        if event.type == pygame.KEYDOWN and event.key == pygame.K_t:
            if trail_mode == "circle":
                trail_mode = "triangle"
            else:
                trail_mode = "circle"
        if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
            restart = True
            collisions = 0
            death_bh = 0

            ast_x = 100
            ast_y = 100
            ast_vx = 2  # if not random_ast else random.randint(3, 7)
            ast_vy = 2
            ast_radius = 10

            planet_x = 400
            planet_y = 300

            star_x = 400
            star_y = 150
            star_vx = random.choice([-10, 10])
            star_vy = 0

            star_history.clear()
            comet_trail.clear()

            game_started = True
            win_game = False
            lose_game = False
        # if event.type == pygame.KEYDOWN and event.key == pygame.K_p:
        #    random_ast = True
            #   pygame.time.Clock().tick(180)
            # ast_vx = random.randint(1, 10)

    # 4. Read User Input (Checking for keyboard presses)
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and not win_game or lose_game:
        star_vx -= star_thrust
    if keys[pygame.K_RIGHT] and not win_game or lose_game:
        star_vx += star_thrust
    if keys[pygame.K_UP] and not win_game or lose_game:
        star_vy -= star_thrust
    if keys[pygame.K_DOWN] and not win_game or lose_game:
        star_vy += star_thrust
    if keys[pygame.K_SPACE] and not win_game or lose_game:
        star_x = 400
        star_y = 150
        star_vx = -3 or 3
        star_vy = 0
        star_history.clear()
        star_captured = False

    planet_star_dist_x = planet_x - star_x
    planet_star_dist_y = planet_y - star_y

    star_ast_dx = star_x - ast_x
    star_ast_dy = star_y - ast_y
    star_ast_dist = (star_ast_dx**2 + star_ast_dy**2)**0.5

    ast_dist_x = planet_x - ast_x
    ast_dist_y = planet_y - ast_y
    ast_total_dist = (ast_dist_x**2 + ast_dist_y**2)**0.5 + 5

    ast_gravity = 5000 / (ast_total_dist**2)
    ast_vx += ast_gravity * (ast_dist_x / ast_total_dist)
    ast_vy += ast_gravity * (ast_dist_y / ast_total_dist)

    if game_started and not win_game or lose_game:
        ast_thrust = 0.15
        if keys[pygame.K_a]:
            ast_vx -= ast_thrust
        if keys[pygame.K_d]:
            ast_vx += ast_thrust
        if keys[pygame.K_w]:
            ast_vy -= ast_thrust
        if keys[pygame.K_s]:
            ast_vy += ast_thrust

    ast_x += ast_vx
    ast_y += ast_vy

    if star_ast_dist < 25 and star_x != planet_x:
        pygame.draw.circle(screen, EXPLOSION, (int(star_x), int(star_y)), 40)
        pygame.display.flip()
        pygame.time.delay(100)

        ast_x = 100
        ast_y = 100
        ast_vx = 2
        ast_vy = 0
        comet_trail.clear()
        collisions += 1

    comet_trail.append((int(ast_x), int(ast_y)))
    if len(comet_trail) > 15:
        comet_trail.pop(0)

    total_dist = (planet_star_dist_x**2 + planet_star_dist_y**2)**0.5 + 5
    gravity_force = 5000 / (total_dist**2)

    if ast_x <= 10 or ast_x >= 790:
        ast_vx = -ast_vx * 0.6
    if ast_y <= 10 or ast_y >= 590:
        ast_vy = -ast_vy * 0.6

    if ast_total_dist < 20:
        ast_x = 100
        ast_y = 100
        ast_vx = 2
        ast_vy = 0
        comet_trail.clear()  # Clears the comet trail when respawning

    if total_dist < 30:
        star_x = planet_x
        star_y = planet_y
        gravity_force = 0
        star_vx = 0
        star_vy = 0

        if not star_captured:
            death_bh += 1
            star_captured = True

    star_vx += gravity_force * (planet_star_dist_x / total_dist)
    star_vy += gravity_force * (planet_star_dist_y / total_dist)

    star_x += star_vx
    star_y += star_vy

    if star_x < 20:
        star_x = 20
        star_vx = -star_vx * 0.6
    elif star_x > 780:
        star_x = 780
        star_vx = -star_vx * 0.6

    if star_y < 20:
        star_y = 20
        star_vy = -star_vy * 0.6
    elif star_y > 580:
        star_y = 580
        star_vy = -star_vy * 0.6

    star_history.append({"x": int(star_x), "y": int(star_y)})
    if len(star_history) > 50:
        star_history.pop(0)

    # 5. Drawing Section
    screen.fill(SPACE_BLACK)  # Wipe the screen clean every frame

    for position in comet_trail:
        pygame.draw.circle(screen, COMET_TRAIL_COLOUR,
                           (int(position[0]), int(position[1])), 4)

    def ast():
        pygame.draw.circle(screen, AST_GRAY, (int(
            ast_x), int(ast_y)), ast_radius)

    ast()

    # Draw a white circle (our star) and planet using our changing coordinates
    for point in star_history:
        tx = point["x"]
        ty = point["y"]

        if trail_mode == "triangle":
            corners = [
                (tx, ty - 6),       # Top point
                (tx + 5, ty + 4),   # Bottom right
                (tx - 5, ty + 4),   # Bottom left
            ]

            pygame.draw.polygon(screen, (255, 188, 33), corners)
        else:
            pygame.draw.circle(screen, (255, 188, 33), (tx, ty), 4)

    win_game = False
    lose_game = False
    if collisions == 10:
        win_game = True
        star_x = 400
        star_y = 150
        star_vx = 0
        star_vy = 0

        ast_x = 100
        ast_y = 100
        ast_vx = 0
        ast_vy = 0
        
        screen.fill(SPACE_BLACK)
        win_surface = game_font.render(
            "You won!", True, STAR_WHITE
        )
        win_rect = win_surface.get_rect(center=(400, 300))
        screen.blit(win_surface, win_rect)
        pygame.time.Clock().tick(0)

    if death_bh == 10:
        lose_game = True
        screen.fill(SPACE_BLACK)
        lose_surface = game_font.render(
            "You lost \nBetter luck next time!", True, STAR_WHITE
        )
        lose_rect = lose_surface.get_rect(center=(400, 300))
        screen.blit(lose_surface, lose_rect)
        pygame.time.Clock().tick(0)

    if not win_game or lose_game:
        pygame.draw.circle(screen, STAR_WHITE, (int(star_x), int(star_y)), 20)
        pygame.draw.circle(screen, EVENT_HORIZON_GOLD,
                           (planet_x, planet_y), 35, 5)
        pygame.draw.circle(screen, TRUE_BLACK, (planet_x, planet_y), 30)

    # 6. Refresh the screen 60 times a second)

    collisions_surface = game_font.render(
        f"Collisions: {collisions}", True, STAR_WHITE)
    collisions_rect = collisions_surface.get_rect(topleft=(15, 15))

    death_bh_surface = game_font.render(
        f"Fell into Black Hole: {death_bh}", True, STAR_WHITE)
    death_bh_rect = death_bh_surface.get_rect(topright=(785, 15))

    screen.blit(collisions_surface, collisions_rect)
    screen.blit(death_bh_surface, death_bh_rect)

    pygame.display.flip()
    pygame.time.Clock().tick(60)
