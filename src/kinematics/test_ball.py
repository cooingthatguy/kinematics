import pygame

# pygame setup
pygame.init()
screen = pygame.display.set_mode(size = (1280,720))
clock = pygame.time.Clock()
running = True
dt = 0

player_pos = pygame.Vector2(x = screen.get_width() / 2, y = screen.get_height() / 2)

while running:
    # poll for events
    # pygame.QUIT means user has clicked X to close window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # fill screen with colour to wipe away anything from last frame
    screen.fill(color = "grey")

    # render game here
    pygame.draw.circle(surface=screen, color = "green", center = player_pos, radius = 40)

    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]:
        player_pos.y -= 300 * dt
    if keys[pygame.K_s]:
        player_pos.y += 300 * dt
    if keys[pygame.K_a]:
        player_pos.x -= 300 * dt
    if keys[pygame.K_d]:
        player_pos.x += 300 * dt

    # flip() the display to work on screen
    pygame.display.flip()

    # limit fps to 60
    # dt is delta time in seconds since last frame - for framerate independent physics
    dt = clock.tick(60) / 1000

pygame.quit()