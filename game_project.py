import os
import random
import pygame

pygame.init()
WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

BACKGROUND = (25, 25, 40)
PLAYER_W = 64
PLAYER_H = 128
SHIELD_THICK = 32
SIDE_GAP = 20
TOP_GAP = 14

#https://opengameart.org/node/137452
FOLDER = os.path.dirname(os.path.abspath(__file__))

shield_image = pygame.image.load(os.path.join(FOLDER, "transparent_shield.png"))
shield_tall = pygame.transform.scale(shield_image, (SHIELD_THICK, PLAYER_H))
shield_short = pygame.transform.scale(shield_image, (SHIELD_THICK, PLAYER_W))
shield_wide = pygame.transform.rotate(shield_short, 90)

turret_image = pygame.image.load(os.path.join(FOLDER, "turret_0_0.png"))
turret_x = WIDTH // 2 - turret_image.get_width() // 2
turret_y = HEIGHT // 2 - turret_image.get_height() // 2

player_x = 100
player_y = 275
player_speed = 4
facing = "down"
walk_timer = 0
shield_on = False

ball_timer = 0
BALL_SIZE = 8
BALL_LIFE = 480
next_ball = 1

ball1_alive = False
ball1_x = 0
ball1_y = 0
ball1_dx = 0
ball1_dy = 0
ball1_age = 0

ball2_alive = False
ball2_x = 0
ball2_y = 0
ball2_dx = 0
ball2_dy = 0
ball2_age = 0

ball3_alive = False
ball3_x = 0
ball3_y = 0
ball3_dx = 0
ball3_dy = 0
ball3_age = 0

ball4_alive = False
ball4_x = 0
ball4_y = 0
ball4_dx = 0
ball4_dy = 0
ball4_age = 0

running = True
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_e:
            shield_on = not shield_on

    moving = True
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player_x = player_x - player_speed
        facing = "left"
    elif keys[pygame.K_RIGHT]:
        player_x = player_x + player_speed
        facing = "right"
    elif keys[pygame.K_UP]:
        player_y = player_y - player_speed
        facing = "up"
    elif keys[pygame.K_DOWN]:
        player_y = player_y + player_speed
        facing = "down"
    else:
        moving = False

    if player_x < 0:
        player_x = 0
    if player_x > WIDTH - PLAYER_W:
        player_x = WIDTH - PLAYER_W
    if player_y < 0:
        player_y = 0
    if player_y > HEIGHT - PLAYER_H:
        player_y = HEIGHT - PLAYER_H

    if moving:
        walk_timer = walk_timer + 1
    else:
        walk_timer = 0
    frame = (walk_timer // 8) % 4

    filename = facing + "_" + str(frame) + ".png"
    player_image = pygame.image.load(os.path.join(FOLDER, filename))

    ball_timer = ball_timer + 1
    if ball_timer >= 120:
        ball_timer = 0
        dx = random.randint(2, 4)
        if random.randint(0, 1) == 0:
            dx = -dx
        dy = random.randint(2, 4)
        if random.randint(0, 1) == 0:
            dy = -dy

        if next_ball == 1:
            ball1_alive = True
            ball1_x = WIDTH // 2
            ball1_y = HEIGHT // 2
            ball1_dx = dx
            ball1_dy = dy
            ball1_age = 0
        elif next_ball == 2:
            ball2_alive = True
            ball2_x = WIDTH // 2
            ball2_y = HEIGHT // 2
            ball2_dx = dx
            ball2_dy = dy
            ball2_age = 0
        elif next_ball == 3:
            ball3_alive = True
            ball3_x = WIDTH // 2
            ball3_y = HEIGHT // 2
            ball3_dx = dx
            ball3_dy = dy
            ball3_age = 0
        else:
            ball4_alive = True
            ball4_x = WIDTH // 2
            ball4_y = HEIGHT // 2
            ball4_dx = dx
            ball4_dy = dy
            ball4_age = 0

        next_ball = next_ball + 1
        if next_ball > 4:
            next_ball = 1

    if ball1_alive:
        ball1_x = ball1_x + ball1_dx
        ball1_y = ball1_y + ball1_dy
        ball1_age = ball1_age + 1
        if ball1_x < BALL_SIZE or ball1_x > WIDTH - BALL_SIZE:
            ball1_dx = -ball1_dx
        if ball1_y < BALL_SIZE or ball1_y > HEIGHT - BALL_SIZE:
            ball1_dy = -ball1_dy
        if ball1_age >= BALL_LIFE:
            ball1_alive = False

    if ball2_alive:
        ball2_x = ball2_x + ball2_dx
        ball2_y = ball2_y + ball2_dy
        ball2_age = ball2_age + 1
        if ball2_x < BALL_SIZE or ball2_x > WIDTH - BALL_SIZE:
            ball2_dx = -ball2_dx
        if ball2_y < BALL_SIZE or ball2_y > HEIGHT - BALL_SIZE:
            ball2_dy = -ball2_dy
        if ball2_age >= BALL_LIFE:
            ball2_alive = False

    if ball3_alive:
        ball3_x = ball3_x + ball3_dx
        ball3_y = ball3_y + ball3_dy
        ball3_age = ball3_age + 1
        if ball3_x < BALL_SIZE or ball3_x > WIDTH - BALL_SIZE:
            ball3_dx = -ball3_dx
        if ball3_y < BALL_SIZE or ball3_y > HEIGHT - BALL_SIZE:
            ball3_dy = -ball3_dy
        if ball3_age >= BALL_LIFE:
            ball3_alive = False

    if ball4_alive:
        ball4_x = ball4_x + ball4_dx
        ball4_y = ball4_y + ball4_dy
        ball4_age = ball4_age + 1
        if ball4_x < BALL_SIZE or ball4_x > WIDTH - BALL_SIZE:
            ball4_dx = -ball4_dx
        if ball4_y < BALL_SIZE or ball4_y > HEIGHT - BALL_SIZE:
            ball4_dy = -ball4_dy
        if ball4_age >= BALL_LIFE:
            ball4_alive = False

    screen.fill(BACKGROUND)
    screen.blit(turret_image, (turret_x, turret_y))

    if ball1_alive:
        pygame.draw.circle(screen, (255, 255, 255), (ball1_x, ball1_y), BALL_SIZE)
    if ball2_alive:
        pygame.draw.circle(screen, (255, 255, 255), (ball2_x, ball2_y), BALL_SIZE)
    if ball3_alive:
        pygame.draw.circle(screen, (255, 255, 255), (ball3_x, ball3_y), BALL_SIZE)
    if ball4_alive:
        pygame.draw.circle(screen, (255, 255, 255), (ball4_x, ball4_y), BALL_SIZE)
    screen.blit(player_image, (player_x, player_y))

    if shield_on:
        if facing == "left":
            screen.blit(shield_tall, (player_x - SHIELD_THICK + SIDE_GAP, player_y))
            if ball1_alive and player_x - SHIELD_THICK + SIDE_GAP < ball1_x < player_x + SIDE_GAP + BALL_SIZE and player_y < ball1_y < player_y + PLAYER_H:
                ball1_alive = False
            if ball2_alive and player_x - SHIELD_THICK + SIDE_GAP < ball2_x < player_x + SIDE_GAP + BALL_SIZE and player_y < ball2_y < player_y + PLAYER_H:
                ball2_alive = False
            if ball3_alive and player_x - SHIELD_THICK + SIDE_GAP < ball3_x < player_x + SIDE_GAP + BALL_SIZE and player_y < ball3_y < player_y + PLAYER_H:
                ball3_alive = False
            if ball4_alive and player_x - SHIELD_THICK + SIDE_GAP < ball4_x < player_x + SIDE_GAP + BALL_SIZE and player_y < ball4_y < player_y + PLAYER_H:
                ball4_alive = False
            

        elif facing == "right":
            screen.blit(shield_tall, (player_x + PLAYER_W - SIDE_GAP, player_y))
            if ball1_alive and player_x + PLAYER_W - SIDE_GAP - BALL_SIZE < ball1_x < player_x + PLAYER_W - SIDE_GAP + SHIELD_THICK and player_y < ball1_y < player_y + PLAYER_H:
                ball1_alive = False
            if ball2_alive and player_x + PLAYER_W - SIDE_GAP - BALL_SIZE < ball2_x < player_x + PLAYER_W - SIDE_GAP + SHIELD_THICK and player_y < ball2_y < player_y + PLAYER_H:
                ball2_alive = False
            if ball3_alive and player_x + PLAYER_W - SIDE_GAP - BALL_SIZE < ball3_x < player_x + PLAYER_W - SIDE_GAP + SHIELD_THICK and player_y < ball3_y < player_y + PLAYER_H:
                ball3_alive = False
            if ball4_alive and player_x + PLAYER_W - SIDE_GAP - BALL_SIZE < ball4_x < player_x + PLAYER_W - SIDE_GAP + SHIELD_THICK and player_y < ball4_y < player_y + PLAYER_H:
                ball4_alive = False
        elif facing == "up":
            screen.blit(shield_wide, (player_x, player_y - SHIELD_THICK + TOP_GAP))
            if ball1_alive and player_y - SHIELD_THICK + TOP_GAP < ball1_y < player_y + TOP_GAP + BALL_SIZE and player_x < ball1_x < player_x + PLAYER_W:
                ball1_alive = False
            if ball2_alive and player_y - SHIELD_THICK + TOP_GAP < ball2_y < player_y + TOP_GAP + BALL_SIZE and player_x < ball2_x < player_x + PLAYER_W:
                ball2_alive = False
            if ball3_alive and player_y - SHIELD_THICK + TOP_GAP < ball3_y < player_y + TOP_GAP + BALL_SIZE and player_x < ball3_x < player_x + PLAYER_W:
                ball3_alive = False
            if ball4_alive and player_y - SHIELD_THICK + TOP_GAP < ball4_y < player_y + TOP_GAP + BALL_SIZE and player_x < ball4_x < player_x + PLAYER_W:
                ball4_alive = False
        else:
            screen.blit(shield_wide, (player_x, player_y + PLAYER_H - TOP_GAP))
            if ball1_alive and player_y + PLAYER_H - TOP_GAP - BALL_SIZE < ball1_y < player_y + PLAYER_H - TOP_GAP + SHIELD_THICK and player_x < ball1_x < player_x + PLAYER_W:
                ball1_alive = False
            if ball2_alive and player_y + PLAYER_H - TOP_GAP - BALL_SIZE < ball2_y < player_y + PLAYER_H - TOP_GAP + SHIELD_THICK and player_x < ball2_x < player_x + PLAYER_W:
                ball2_alive = False
            if ball3_alive and player_y + PLAYER_H - TOP_GAP - BALL_SIZE < ball3_y < player_y + PLAYER_H - TOP_GAP + SHIELD_THICK and player_x < ball3_x < player_x + PLAYER_W:
                ball3_alive = False
            if ball4_alive and player_y + PLAYER_H - TOP_GAP - BALL_SIZE < ball4_y < player_y + PLAYER_H - TOP_GAP + SHIELD_THICK and player_x < ball4_x < player_x + PLAYER_W:
                ball4_alive = False
        

    pygame.display.flip()

    clock.tick(60)

pygame.quit()