import pygame
import math

# pygame setup
pygame.init()
screen = pygame.display.set_mode(size = (1280,720))
clock = pygame.time.Clock()
running = True
dt = 0

font = pygame.font.Font(None, size = 36)

player_pos = pygame.Vector2(x = screen.get_width() / 2, y = screen.get_height() / 2)
anchor_pos = pygame.Vector2(x = screen.get_width() / 2, y = screen.get_height() / 2)
line_length = 300
line_angle = 0
anchor_end_pos = pygame.Vector2(anchor_pos.x + line_length, anchor_pos.y)


while running:
    # poll for events
    # pygame.QUIT means user has clicked X to close window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # fill screen with colour to wipe away anything from last frame
    screen.fill(color = "grey")

    # render game here
    # pygame.draw.circle(surface=screen, color = "green", center = player_pos, radius = 40)
    angle_text = font.render(text = f"Angle: {line_angle}",antialias = True, color = "black")
    screen.blit(source = angle_text, dest = (10, 10))

    pygame.draw.line(surface = screen, color = "black", start_pos = anchor_pos, end_pos = anchor_end_pos, width = 10)

    keys = pygame.key.get_pressed()
    if keys[pygame.K_a]:
            line_angle += 30 * dt
    if keys[pygame.K_d]:
            line_angle -= 30 * dt

    line_angle = line_angle % 360
    line_angle_rad = math.radians(line_angle)

    anchor_end_pos = pygame.Vector2(x = anchor_pos.x + line_length*math.cos(line_angle_rad), y = anchor_pos.y - line_length*math.sin(line_angle_rad))
    
    
    # if keys[pygame.K_w]:
    #     player_pos.y -= 300 * dt
    # if keys[pygame.K_s]:
    #     player_pos.y += 300 * dt
    # if keys[pygame.K_a]:
    #     player_pos.x -= 300 * dt
    # if keys[pygame.K_d]:
    #     player_pos.x += 300 * dt

    # flip() the display to work on screen
    pygame.display.flip()

    # limit fps to 60
    # dt is delta time in seconds since last frame - for framerate independent physics
    dt = clock.tick(60) / 100

pygame.quit()