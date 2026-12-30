import pygame
import math

# pygame setup
pygame.init()
screen = pygame.display.set_mode(size = (1280,720))
clock = pygame.time.Clock()
running = True
dt = 0

font = pygame.font.Font(None, size = 36)

## ARM DEFINITIONS

# universal arm definitions
arm_thickness = 10

# arm 1 defintions
arm1_line_length = 300
arm1_line_angle = 0
arm1_anchor_pos = pygame.Vector2(x = screen.get_width() / 2, y = screen.get_height() / 2)
arm1_end_pos = pygame.Vector2(x = arm1_anchor_pos.x + arm1_line_length, y = arm1_anchor_pos.y)

# arm 2 definitions
arm2_line_length = 200
arm2_line_angle = 0
arm2_anchor_pos = arm1_end_pos
arm2_end_pos = pygame.Vector2(x = arm2_anchor_pos.x + arm2_line_length, y = arm2_anchor_pos.y)

# hinge definitions
hinge_size = 10

# endpoint definitions
final_end_pos = pygame.Vector2(x = 0, y= 0)

while running:
    # poll for events
    # pygame.QUIT means user has clicked X to close window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # fill screen with colour to wipe away anything from last frame
    screen.fill(color = "purple")

    ## GAME RENDERING

    ### ARM TEXTS
    
    # arm 1 text
    arm1_angle_text = font.render(text = f"Arm 1 Angle: {arm1_line_angle}",antialias = True, color = "black")
    screen.blit(source = arm1_angle_text, dest = (10, 10))

    # arm 2 text
    arm2_angle_text = font.render(text = f"Arm 2 Angle: {arm2_line_angle}",antialias = True, color = "green")
    screen.blit(source = arm2_angle_text, dest = (10, 50))

    # endpoint text
    endpoint_angle_text = font.render(text = f"Endpoint pos: {final_end_pos.x}, {final_end_pos.y}",antialias = True, color = "black")
    screen.blit(source = endpoint_angle_text, dest = (10, 90))
    

    ### ARM DRAWING

    # draw arm 1
    pygame.draw.line(surface = screen, color = "black", start_pos = arm1_anchor_pos, end_pos = arm1_end_pos, width = arm_thickness)

    # draw arm 1 hinge
    pygame.draw.circle(surface = screen, color = "grey", center = arm1_anchor_pos, radius = hinge_size)


    # draw arm 2
    pygame.draw.line(surface = screen, color = "green", start_pos = arm2_anchor_pos, end_pos = arm2_end_pos, width = arm_thickness)

    # draw arm 2 hinge
    pygame.draw.circle(surface = screen, color = "grey", center = arm2_anchor_pos, radius = hinge_size)



    ### ARM CONTROL
    keys = pygame.key.get_pressed()
    
    # control arm 1
    if keys[pygame.K_a]:
            arm1_line_angle += 30 * dt
    if keys[pygame.K_d]:
            arm1_line_angle -= 30 * dt

    # control arm 2
    if keys[pygame.K_LEFT]:
        arm2_line_angle += 60 * dt
    if keys[pygame.K_RIGHT]:
        arm2_line_angle -= 60 * dt

    # reset arms
    if keys[pygame.K_r]:
            arm1_line_angle = 0 * dt
            arm2_line_angle = 0 * dt
    

    ### MATH CONVERSIONS

    # arm 1 conversion
    arm1_line_angle = arm1_line_angle % 360
    arm1_line_angle_rad = math.radians(arm1_line_angle)

    # arm 2 conversion
    arm2_line_angle = arm2_line_angle % 360
    arm2_line_angle_rad = math.radians(arm2_line_angle)

    ### REDEFINE ARM POS AND ENDPOINTS

    # redefine arm 1
    arm1_end_pos = pygame.Vector2(x = arm1_anchor_pos.x + arm1_line_length*math.cos(arm1_line_angle_rad), y = arm1_anchor_pos.y - arm1_line_length*math.sin(arm1_line_angle_rad))

    # redefine arm 2
    arm2_anchor_pos = arm1_end_pos
    arm2_end_pos = pygame.Vector2(x = arm2_anchor_pos.x + arm2_line_length*math.cos(arm2_line_angle_rad), y = arm2_anchor_pos.y - arm2_line_length*math.sin(arm2_line_angle_rad))

    final_end_pos = arm2_end_pos

    # flip() the display to work on screen
    pygame.display.flip()

    # limit fps to 60
    # dt is delta time in seconds since last frame - for framerate independent physics
    dt = clock.tick(60) / 100

pygame.quit()