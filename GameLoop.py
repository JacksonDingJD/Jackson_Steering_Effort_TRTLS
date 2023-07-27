from Suspension import *
from SuspensionVisualizer import *

WINDOW_SURFACE = pygame.HWSURFACE | pygame.DOUBLEBUF | pygame.RESIZABLE
fpsClock = pygame.time.Clock()

### initialisation
pygame.init()
window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT), WINDOW_SURFACE)
pygame.display.set_caption("SuspensionVisualizer")

# Drawing on

rot = [300, 0]
scale = 400
shift = [800, 200]
print(pygame.ver)
suspension_geometry_right = [[0.2, 0, 0.4],  # UF_Chassis_Attachment
                             [0.2, 0.3, 0.4],  # UR_Chassis_Attachment
                             [0.2, 0, 0.1],  # LF_Chassis_Attachment1
                             [0.2, 0.3, 0.1],  # LR_Chassis_Attachment
                             [0.5, 0.15, 0.3],  # U_Upright_Attachment
                             [0.5, 0.15, 0.1],  # L_Upright_Attachment
                             [0.25, 0.15, 0.5],  # PR_Rocker_Attachment
                             [0.47, 0.15, 0.12],  # PR_Upright_Attachment
                             [0.15, 0.15, 0.5],  # S_Rocker_Attachment
                             [0.1, 0.15, 0.35],  # S_Chassis_Attachment
                             [0.2, 0.15, 0.45],  # Rocker_Attachment
                             [0, 1, 0]]  # Rocker_Rotation
suspension_geometry_left = [[-0.2, 0, 0.4],  # UF_Chassis_Attachment
                            [-0.2, 0.3, 0.4],  # UR_Chassis_Attachment
                            [-0.2, 0, 0.1],  # LF_Chassis_Attachment1
                            [-0.2, 0.3, 0.1],  # LR_Chassis_Attachment
                            [-0.5, 0.15, 0.3],  # U_Upright_Attachment
                            [-0.5, 0.15, 0.1],  # L_Upright_Attachment
                            [-0.25, 0.15, 0.5],  # PR_Rocker_Attachment
                            [-0.47, 0.15, 0.12],  # PR_Upright_Attachment
                            [-0.15, 0.15, 0.5],  # S_Rocker_Attachment
                            [-0.1, 0.15, 0.35],  # S_Chassis_Attachment
                            [-0.2, 0.15, 0.45],  # Rocker_Attachment
                            [-0, 1, 0]]  # Rocker_Rotation
suspension_geometry_right_fr = [[0.2, 1, 0.4],  # UF_Chassis_Attachment
                            [0.2, 1.3, 0.4],  # UR_Chassis_Attachment
                            [0.2, 1, 0.1],  # LF_Chassis_Attachment1
                            [0.2, 1.3, 0.1],  # LR_Chassis_Attachment
                            [0.5, 1.15, 0.3],  # U_Upright_Attachment
                            [0.5, 1.15, 0.1],  # L_Upright_Attachment
                            [0.25, 1.15, 0.1],  # PR_Rocker_Attachment
                            [0.47, 1.15, 0.28],  # PR_Upright_Attachment
                            [0.15, 1.15, 0.1],  # S_Rocker_Attachment
                            [0.1, 1.15, 0.3],  # S_Chassis_Attachment
                            [0.2, 1.15, 0.2],  # Rocker_Attachment
                            [0, 1, 0]]  # Rocker_Rotation
suspension_geometry_left_fr = [[-0.2, 1, 0.4],  # UF_Chassis_Attachment
                            [-0.2, 1.3, 0.4],  # UR_Chassis_Attachment
                            [-0.2, 1, 0.1],  # LF_Chassis_Attachment1
                            [-0.2, 1.3, 0.1],  # LR_Chassis_Attachment
                            [-0.5, 1.15, 0.3],  # U_Upright_Attachment
                            [-0.5, 1.15, 0.1],  # L_Upright_Attachment
                            [-0.25, 1.15, 0.1],  # PR_Rocker_Attachment
                            [-0.47, 1.15, 0.28],  # PR_Upright_Attachment
                            [-0.15, 1.15, 0.1],  # S_Rocker_Attachment
                            [-0.1, 1.15, 0.3],  # S_Chassis_Attachment
                            [-0.2, 1.15, 0.2],  # Rocker_Attachment
                            [-0, 1, 0]]  # Rocker_Rotation
sus_one = double_wishbone("r", 'ps', suspension_geometry_right)
sus_two = double_wishbone("l", 'ps', suspension_geometry_left)
sus_three = double_wishbone("r", 'pl', suspension_geometry_right_fr)
sus_four = double_wishbone("l", 'pl', suspension_geometry_left_fr)
current_time = pygame.time.get_ticks()

print("init")

# mainloop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit
    current_time = pygame.time.get_ticks()
    # print(current_time)
    speed = 2
    amplitude = 7
    sim_time = (current_time % ((1 / speed) * 6000)) / (1 / speed * 6000)
    # print(sim_time)
    oscillation_time = amplitude * np.absolute(sim_time * 4 - 2) - 1

    window.fill(NAVY)
    # coordinate axis drawing
    font = pygame.font.SysFont(None, 30)
    pygame.draw.line(window, WHITE, [WINDOW_WIDTH - 300, 200],
                     Vec('c', [1, 0, 0]).view(rot, 100, [WINDOW_WIDTH - 300, 200]), width=5)
    img = font.render('x', True, WHITE)
    window.blit(img, Vec('c', [1, 0, 0]).view(rot, 100, [WINDOW_WIDTH - 300, 190]))
    pygame.draw.line(window, ORANGE, [WINDOW_WIDTH - 300, 200],
                     Vec('c', [0, 0, 1]).view(rot, 100, [WINDOW_WIDTH - 300, 200]), width=5)
    img = font.render('z', True, ORANGE)
    window.blit(img, Vec('c', [0, 0, 1]).view(rot, 100, [WINDOW_WIDTH - 300, 190]))
    pygame.draw.line(window, SKY, [WINDOW_WIDTH - 300, 200],
                     Vec('c', [0, 1, 0]).view(rot, 100, [WINDOW_WIDTH - 300, 200]), width=5)
    img = font.render('y', True, SKY)
    window.blit(img, Vec('c', [0, 1, 0]).view(rot, 100, [WINDOW_WIDTH - 300, 190]))

    # draw suspension
    suspension_draw(sus_one, oscillation_time, window, rot, scale, shift, 0.00001)
    suspension_draw(sus_two, -oscillation_time, window, rot, scale, shift, 0.00001)
    suspension_draw(sus_three, oscillation_time, window, rot, scale, shift, 0.00001)
    suspension_draw(sus_four, -oscillation_time, window, rot, scale, shift, 0.00001)


    pygame.display.flip()
    fpsClock.tick(FPS)
