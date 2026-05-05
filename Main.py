import pygame, sys, random
pygame.init()

# Screen
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pong Pro")

# Colors
WHITE, BLACK = (255,255,255), (0,0,0)

# Font
font = pygame.font.SysFont(None, 50)

# Paddles & Ball
player = pygame.Rect(20, HEIGHT//2 - 50, 10, 100)
ai = pygame.Rect(WIDTH - 30, HEIGHT//2 - 50, 10, 100)
ball = pygame.Rect(WIDTH//2 - 10, HEIGHT//2 - 10, 20, 20)

ball_speed = [random.choice((4,-4)), random.choice((4,-4))]
paddle_speed = 6

player_score = 0
ai_score = 0

clock = pygame.time.Clock()

def reset_ball():
    ball.center = (WIDTH//2, HEIGHT//2)
    ball_speed[0] = random.choice((4,-4))
    ball_speed[1] = random.choice((4,-4))

# Game loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Player control (W/S)
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w] and player.top > 0:
        player.y -= paddle_speed
    if keys[pygame.K_s] and player.bottom < HEIGHT:
        player.y += paddle_speed

    # Simple AI movement
    if ai.centery < ball.centery and ai.bottom < HEIGHT:
        ai.y += paddle_speed - 2
    if ai.centery > ball.centery and ai.top > 0:
        ai.y -= paddle_speed - 2

    # Move ball
    ball.x += ball_speed[0]
    ball.y += ball_speed[1]

    # Wall collision
    if ball.top <= 0 or ball.bottom >= HEIGHT:
        ball_speed[1] *= -1

    # Paddle collision (adds angle effect)
    if ball.colliderect(player) or ball.colliderect(ai):
        ball_speed[0] *= -1
        ball_speed[1] += random.choice([-1, 1])

    # Scoring
    if ball.left <= 0:
        ai_score += 1
        reset_ball()
    if ball.right >= WIDTH:
        player_score += 1
        reset_ball()

    # Draw
    screen.fill(BLACK)

    pygame.draw.rect(screen, WHITE, player)
    pygame.draw.rect(screen, WHITE, ai)
    pygame.draw.ellipse(screen, WHITE, ball)

    # Middle line
    for i in range(0, HEIGHT, 20):
        pygame.draw.rect(screen, WHITE, (WIDTH//2 - 2, i, 4, 10))

    # Score display
    player_text = font.render(str(player_score), True, WHITE)
    ai_text = font.render(str(ai_score), True, WHITE)
    screen.blit(player_text, (WIDTH//4, 20))
    screen.blit(ai_text, (WIDTH*3//4, 20))

    pygame.display.flip()
    clock.tick(60)
