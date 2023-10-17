from matplotlib import pyplot as plt

from CarBodyVisualizer import *
from Steering import *
from SteeringVisualizer import *
from Suspension import *
from SuspensionVisualizer import *

WINDOW_SURFACE = pygame.HWSURFACE | pygame.DOUBLEBUF | pygame.RESIZABLE
fpsClock = pygame.time.Clock()

# initialisation
pygame.init()
window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT), WINDOW_SURFACE)
pygame.display.set_caption("SuspensionVisualizer")

# Drawing on

rot = [0, 0, 0]
scale = 300
shift = [750, 400]
rot_sensitivity = 0.2
drag_sensitivity = 1
mouse_rot_x = 0
mouse_rot_y = 90
mouse_drag_x = 0
mouse_drag_y = 0
mouse_held = False
iterations = 15
print(pygame.ver)
# x is left/right, y is forwards/backwards, z is up/down
suspension_geometry_right_r = [[0.25, -0.5, 0.3],  # UF_Chassis_Attachment
                               [0.25, -0.8, 0.3],  # UR_Chassis_Attachment
                               [0.2, -0.5, 0.15],  # LF_Chassis_Attachment1
                               [0.2, -0.8, 0.15],  # LR_Chassis_Attachment
                               [0.5, -0.65, 0.3],  # U_Upright_Attachment
                               [0.5, -0.65, 0.1],  # L_Upright_Attachment
                               [0.25, -0.65, 0.5],  # PR_Rocker_Attachment
                               [0.47, -0.65, 0.12],  # PR_Upright_Attachment
                               [0.15, -0.65, 0.5],  # S_Rocker_Attachment
                               [0.1, -0.65, 0.35],  # S_Chassis_Attachment
                               [0.2, -0.65, 0.45],  # Rocker_Attachment
                               [0.2, -0.75, 0.45],  # Rocker_Attachment2
                               [0.2, -0.75, 0.2],  # Tie_Rack_Attachment
                               [0.5, -0.75, 0.2],  # Tie_Upright_Attachment
                               [0.53, -0.65, 0.2],  # Wheel_COM
                               [0.5, -0.65, 0.2]]  # Wheel_Spindle
suspension_geometry_left_r = [[-0.25, -0.5, 0.3],  # UF_Chassis_Attachment
                              [-0.25, -0.8, 0.3],  # UR_Chassis_Attachment
                              [-0.2, -0.5, 0.15],  # LF_Chassis_Attachment1
                              [-0.2, -0.8, 0.15],  # LR_Chassis_Attachment
                              [-0.5, -0.65, 0.3],  # U_Upright_Attachment
                              [-0.5, -0.65, 0.1],  # L_Upright_Attachment
                              [-0.25, -0.65, 0.5],  # PR_Rocker_Attachment
                              [-0.47, -0.65, 0.12],  # PR_Upright_Attachment
                              [-0.15, -0.65, 0.5],  # S_Rocker_Attachment
                              [-0.1, -0.65, 0.35],  # S_Chassis_Attachment
                              [-0.2, -0.65, 0.45],  # Rocker_Attachment
                              [-0.2, -0.75, 0.45],  # Rocker_Attachment2
                              [-0.2, -0.75, 0.2],  # Tie_Rack_Attachment
                              [-0.5, -0.75, 0.2],  # Tie_Upright_Attachment
                              [-0.53, -0.65, 0.2],  # Wheel_COM
                              [-0.5, -0.65, 0.2]]  # Wheel_Spindle
suspension_geometry_right_fr = [[0.25, 0.8, 0.3],  # UF_Chassis_Attachment
                                [0.25, 0.5, 0.3],  # UR_Chassis_Attachment
                                [0.2, 0.8, 0.15],  # LF_Chassis_Attachment1
                                [0.2, 0.5, 0.15],  # LR_Chassis_Attachment
                                [0.5, 0.65, 0.3],  # U_Upright_Attachment
                                [0.5, 0.65, 0.1],  # L_Upright_Attachment
                                [0.2, 0.65, 0.1],  # PR_Rocker_Attachment
                                [0.47, 0.65, 0.28],  # PR_Upright_Attachment
                                [0.2, 0.65, 0.2],  # S_Rocker_Attachment
                                [0.1, 0.65, 0.25],  # S_Chassis_Attachment
                                [0.15, 0.65, 0.15],  # Rocker_Attachment
                                [0.15, 0.75, 0.15],  # Rocker_Attachment2
                                [0.2, 0.75, 0.2],  # Tie_Rack_Attachment
                                [0.5, 0.75, 0.2],  # Tie_Upright_Attachment
                                [0.53, 0.65, 0.2],  # Wheel_COM
                                [0.5, 0.65, 0.2]]  # Wheel_Spindle
suspension_geometry_left_fr = [[-0.25, 0.8, 0.3],  # UF_Chassis_Attachment
                               [-0.25, 0.5, 0.3],  # UR_Chassis_Attachment
                               [-0.2, 0.8, 0.15],  # LF_Chassis_Attachment1
                               [-0.2, 0.5, 0.15],  # LR_Chassis_Attachment
                               [-0.5, 0.65, 0.3],  # U_Upright_Attachment
                               [-0.5, 0.65, 0.1],  # L_Upright_Attachment
                               [-0.2, 0.65, 0.1],  # PR_Rocker_Attachment
                               [-0.47, 0.65, 0.28],  # PR_Upright_Attachment
                               [-0.2, 0.65, 0.2],  # S_Rocker_Attachment
                               [-0.1, 0.65, 0.25],  # S_Chassis_Attachment
                               [-0.15, 0.65, 0.15],  # Rocker_Attachment
                               [-0.15, 0.75, 0.15],  # Rocker_Attachment2
                               # Tie_Rack_Attachment should equal steering geometry
                               [-0.2, 0.75, 0.2],
                               [-0.5, 0.75, 0.2],  # Tie_Upright_Attachment
                               [-0.53, 0.65, 0.2],  # Wheel_COM
                               [-0.5, 0.65, 0.2]]  # Wheel_Spindle
steering_geometry_front = [[-0.2, 0.75, 0.2],  # left side rack
                           [0.2, 0.75, 0.2]]  # right side rack
steering_geometry_rear = [[-0.2, -0.75, 0.2],  # left side rack
                          [0.2, -0.75, 0.2]]  # right side rack
sus_one = doubleWishbone('ps', suspension_geometry_right_r)
sus_two = doubleWishbone('ps', suspension_geometry_left_r)
sus_three = doubleWishbone('pl', suspension_geometry_right_fr)
sus_four = doubleWishbone('pl', suspension_geometry_left_fr)
steer_front = steering(steering_geometry_front, 0.01)
steer_rear = steering(steering_geometry_rear, 0)
start_time = pygame.time.get_ticks()
first = 1
print("init")
unresult = np.empty([1, 6])
unresult2 = []
# mainloop
run = True
while run:

    for event in pygame.event.get():
        mouse_rot_x %= 360
        mouse_rot_y %= 360
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit

        click = pygame.mouse.get_pressed()
        if click[2] and mouse_held == True:  # evaluate left button
            mouse_pos = pygame.mouse.get_rel()
            mouse_rot_x += mouse_pos[0] * rot_sensitivity
            mouse_rot_y -= mouse_pos[1] * rot_sensitivity
        if click[0] and mouse_held == True:
            mouse_pos = pygame.mouse.get_rel()
            mouse_drag_x += mouse_pos[0] * drag_sensitivity
            mouse_drag_y -= mouse_pos[1] * drag_sensitivity
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_held = True
            pygame.mouse.get_rel()
        if event.type == pygame.MOUSEBUTTONUP:
            mouse_held = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                mouse_rot_x = 45 * round(mouse_rot_x / 45)
                mouse_rot_y = 45 * round(mouse_rot_y / 45)
                mouse_drag_x = 0
                mouse_drag_y = 0
            if event.key == pygame.K_q:
                run = False
        if event.type == pygame.MOUSEWHEEL:
            scale += 50 * event.y
            if scale <= 50:
                scale = 50

    current_time = pygame.time.get_ticks()-start_time
    # print(current_time)
    speed = 4
    amplitude = 3
    sim_time = (current_time % ((1 / speed) * 6000)) / (1 / speed * 6000)
    sim_time2 = (current_time % ((0.3 / speed) * 6000)) / (0.3 / speed * 6000)
    # print(sim_time)
    oscillation_time = amplitude * (np.absolute(sim_time * 4 - 2) - 1)
    oscillation_time2 = amplitude / 5 * (np.absolute(sim_time2 * 4 - 2) - 1)
    # print(oscillation_time)
    window.fill(DARK_BLUE)
    # coordinate axis drawing
    font = pygame.font.SysFont(None, 30)
    pygame.draw.line(window, WHITE, [WINDOW_WIDTH - 300, 200],
                     Vec('c', [1, 0, 0]).view(rot, 100, [WINDOW_WIDTH - 300, 200]), width=5)
    img = font.render('x', True, WHITE)
    window.blit(img, Vec('c', [1, 0, 0]).view(
        rot, 100, [WINDOW_WIDTH - 300, 190]))
    pygame.draw.line(window, ORANGE, [WINDOW_WIDTH - 300, 200],
                     Vec('c', [0, 0, 1]).view(rot, 100, [WINDOW_WIDTH - 300, 200]), width=5)
    img = font.render('z', True, ORANGE)
    window.blit(img, Vec('c', [0, 0, 1]).view(
        rot, 100, [WINDOW_WIDTH - 300, 190]))
    pygame.draw.line(window, SKY, [WINDOW_WIDTH - 300, 200],
                     Vec('c', [0, 1, 0]).view(rot, 100, [WINDOW_WIDTH - 300, 200]), width=5)
    img = font.render('y', True, SKY)
    window.blit(img, Vec('c', [0, 1, 0]).view(
        rot, 100, [WINDOW_WIDTH - 300, 190]))

    # draw suspension
    body_draw(suspension_geometry_left_fr, suspension_geometry_right_fr, suspension_geometry_left_r,
              suspension_geometry_right_r, BLUE, window, rot, scale, shift)

    rack_l_fr, rack_r_fr = steer_front.calculate_rack_position(
        oscillation_time2)
    rack_l_r, rack_r_r = steer_rear.calculate_rack_position(oscillation_time2)
    front_right = sus_three.update_arm_pos(
        -oscillation_time+5, rack_r_fr, iterations)
    front_left = sus_four.update_arm_pos(
        oscillation_time-5, rack_l_fr, iterations)
    rear_right = sus_one.update_arm_pos(
        oscillation_time+5, rack_r_r, iterations)
    rear_left = sus_two.update_arm_pos(-oscillation_time-5,
                                       rack_l_r, iterations)
    # lat, long, braking, tire_radq

    unresult = np.vstack(
        (unresult, sus_three.calculate_forces(1000, 0, 0, 0.2)))
    # sus_three.calculate_forces(-10000, 0, 0, 0.2)

    suspension_draw(sus_three, window, rot, scale, shift)
    suspension_draw(sus_four, window, rot, scale, shift)
    suspension_draw(sus_one, window, rot, scale, shift)
    suspension_draw(sus_two, window, rot, scale, shift)

    steering_draw(steer_front, oscillation_time2,
                  SALMON, window, rot, scale, shift)

    roll_angle = np.arctan(
        (rear_left[2] - rear_right[2]) / rear_right[0] / 2) * 180 / np.pi
    pitch_angle = np.arctan(
        (front_right[2] - rear_right[2]) / (front_right[1] - rear_right[1])) * 180 / np.pi
    rot = [mouse_rot_y + pitch_angle * (np.abs(180 - mouse_rot_x) - 90) / 90 - roll_angle * (
        np.abs(-np.abs(-90 + mouse_rot_x) + 180) - 90) / 90,
        roll_angle * (np.abs(180 - mouse_rot_x) - 90) / 90 + pitch_angle * (
        np.abs(-np.abs(-90 + mouse_rot_x) + 180) - 90) / 90, mouse_rot_x]
    shift = [750 + mouse_drag_x*drag_sensitivity,
             400 - mouse_drag_y*drag_sensitivity]
    # note, mesh is necessary to rotate plane to properly show this, as pitch centre is not at 0,0
    pygame.display.flip()
    fpsClock.tick(FPS)
unresult = np.delete(unresult, 0, 0)
unresult = unresult.round(decimals=5)
unresult = np.transpose(unresult)

print(unresult)
plt.plot(np.transpose(unresult), linewidth=4)
plt.legend(["LR", "LF", "UR", "UF", "TIE", "NORMAL"])

plt.show()
