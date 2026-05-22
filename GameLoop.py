from matplotlib import pyplot as plt
import sys
from CarBodyVisualizer import *
from Steering import *
from SteeringVisualizer import *
from Suspension import *
from SuspensionVisualizer import *
from IO import *
from GameLoopTools import *

#temp For Vedansh Only
#F/R for front/rear
#everything will print in the terminal

# ── Simplified Lateral Load Transfer Parameters ───────────────────────────────
# TODO: replace placeholder values with actual vehicle data before final analysis
TOTAL_MASS        = 273.20322    # kg  — car + driver (placeholder)
CG_HEIGHT         = 0.288544   # m   — CG height above ground (placeholder)
FRONT_WEIGHT_DIST = 0.45   # fraction of total weight on front axle (placeholder)
FRONT_TRACK       = 1.18364   # m   — front track width (placeholder)
# REAR_TRACK      = 1.1684   # m   — rear track width (placeholder, not needed for front-only analysis)
# WHEELBASE       = 1.57   # m   (placeholder, not needed for simplified model)

CORNERING_LAT = 1.8  # G's lateral acceleration

# Simplified lateral load transfer:
#   Front axle lateral force = mass * ay * front_weight_fraction
#   Outer corner assumed to carry full front axle lateral force (worst-case)
ay = CORNERING_LAT * 9.81
F_Lat = -(TOTAL_MASS * ay * FRONT_WEIGHT_DIST)  # N, negative = inward toward car centre

# Pure cornering — no braking or acceleration
F_Long  = 0
F_Brake = 0
R_Long  = 0
R_Lat   = 0
R_Brake = 0

# ── Original load cases preserved for reference ───────────────────────────────
# BRAKING_LONG = 1.8
# ACCEL_LONG = BRAKING_LONG

# Braking Loads
# F_Long = 1775.03; F_Lat = 0; F_Brake = -355.01
# R_Long = 1206.22; R_Lat = 0; R_Brake = -241.24
# load_case = " Braking"
# title = f"Braking @ {BRAKING_LONG}G MAX + Full Braking Torque"

# Acceleration Loads
# F_Long = 0; F_Lat = 0; F_Brake = 0
# R_Long = -1628.11; R_Lat = 0; R_Brake = 0
# load_case = " Acceleration"
# title = f"Accel @ {ACCEL_LONG}G MAX"

# Lateral Loads
# F_Long = 0; F_Lat = -3615.10; F_Brake = 0
# R_Long = 0; R_Lat = -3877.49; R_Brake = 0
# load_case = " Lateral"
# title = f"Cornering @ {CORNERING_LAT}G MAX"

# 70% Combined Loads
# F_Long = 1242.52; F_Lat = -2530.57; F_Brake = -248.50
# R_Long = 0; R_Lat = 0; R_Brake = 0
# load_case = " 70%"
# title = f"Braking @ {BRAKING_LONG}G (70%) + Cornering @ {CORNERING_LAT}G (70%)"
# ─────────────────────────────────────────────────────────────────────────────

load_case = " Pure Cornering"
title = f"Steering Effort Analysis — {CORNERING_LAT}G Cornering (Simplified LTT)"

front_subtitle = "Front" + load_case
rear_subtitle = "Rear" + load_case

front_title = title
rear_title = front_title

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

suspension_geometry_right_f, suspension_geometry_left_f, suspension_geometry_right_r, suspension_geometry_left_r = get_geometry()
steering_geometry_front = [
    suspension_geometry_left_f[12],  # left side rack
    suspension_geometry_right_f[12],
]  # right side rack
steering_geometry_rear = [
    suspension_geometry_left_r[12],  # left side rack
    suspension_geometry_right_r[12],
]  # right side rack
steer_front = steering(steering_geometry_front, 0.01)
steer_rear = steering(steering_geometry_rear, 0)
sus_one = doubleWishbone("pl", suspension_geometry_right_r, steer_rear)
sus_two = doubleWishbone("pl", suspension_geometry_left_r, steer_rear)
sus_three = doubleWishbone("pl", suspension_geometry_right_f, steer_front)
sus_four = doubleWishbone("pl", suspension_geometry_left_f, steer_front)
start_time = pygame.time.get_ticks()
first = 1
print("init")
unresult = np.empty([1, 6])
unresult2 = np.empty([1, 6])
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

    # timer and oscillations driver
    current_time = pygame.time.get_ticks() - start_time
    # speed amplitude shift
    # oscillation_time = oscillation_generator(current_time, 5, 5, -2)  # bump/droop — disabled for steering effort analysis
    oscillation_time = 0  # suspension frozen at design ride height
    oscillation_time2 = oscillation_generator(current_time, 8, 2.2098, 0)
    window.fill(DARK_BLUE)

    # coordinate axis drawing
    font = pygame.font.SysFont(None, 30)
    pygame.draw.line(
        window,
        WHITE,
        [WINDOW_WIDTH - 300, 200],
        Vec("c", [1, 0, 0]).view(rot, 100, [WINDOW_WIDTH - 300, 200]),
        width=5,
    )
    img = font.render("x", True, WHITE)
    window.blit(img, Vec("c", [1, 0, 0]).view(
        rot, 100, [WINDOW_WIDTH - 300, 190]))
    pygame.draw.line(
        window,
        ORANGE,
        [WINDOW_WIDTH - 300, 200],
        Vec("c", [0, 0, 1]).view(rot, 100, [WINDOW_WIDTH - 300, 200]),
        width=5,
    )
    img = font.render("z", True, ORANGE)
    window.blit(img, Vec("c", [0, 0, 1]).view(
        rot, 100, [WINDOW_WIDTH - 300, 190]))
    pygame.draw.line(
        window,
        SKY,
        [WINDOW_WIDTH - 300, 200],
        Vec("c", [0, 1, 0]).view(rot, 100, [WINDOW_WIDTH - 300, 200]),
        width=5,
    )
    img = font.render("y", True, SKY)
    window.blit(img, Vec("c", [0, 1, 0]).view(
        rot, 100, [WINDOW_WIDTH - 300, 190]))

    # draw suspension
    body_draw(
        suspension_geometry_left_f,
        suspension_geometry_right_f,
        suspension_geometry_left_r,
        suspension_geometry_right_r,
        BLUE,
        window,
        rot,
        scale,
        shift,
    )

    steer_front.calculate_rack_position(oscillation_time2)
    steer_rear.calculate_rack_position(oscillation_time2)

    front_right = sus_three.update_arm_pos(-oscillation_time, iterations)
    front_left = sus_four.update_arm_pos(oscillation_time, iterations)
    rear_right = sus_one.update_arm_pos(-oscillation_time, iterations)
    rear_left = sus_two.update_arm_pos(oscillation_time, iterations)
    # lat, long, braking, tire_radq
    # oscillation_lat = oscillation_generator(current_time, 4, 1900, 0)
    # oscillation_long = oscillation_generator(current_time, 1, 1900, 0)
    # oscillation_brake = oscillation_generator(current_time, 2, 200, 0)


    # Outer wheel switches with steering direction — left turn = right outer, right turn = left outer
    if oscillation_time2 <= 0:  # left turn
        active_F_Lat = -(TOTAL_MASS * ay * FRONT_WEIGHT_DIST)
        outer_forces = sus_three.calculate_forces(F_Long, active_F_Lat, F_Brake, 0.2)
    else:  # right turn
        active_F_Lat = (TOTAL_MASS * ay * FRONT_WEIGHT_DIST)
        outer_forces = sus_four.calculate_forces(F_Long, active_F_Lat, F_Brake, 0.2)
    unresult = np.vstack((unresult, outer_forces))

    unresult2 = np.vstack(
        (unresult2, sus_one.calculate_forces(R_Long,R_Lat , R_Brake, 0.2)))
    

    # note, mesh is necessary to rotate plane to properly show this, as pitch centre is not at 0,0
    roll_angle = (
        np.arctan((rear_left[2] - rear_right[2]) /
                  rear_right[0] / 2) * 180 / np.pi
    )
    pitch_angle = (
        np.arctan((front_right[2] - rear_right[2]) /
                  (front_right[1] - rear_right[1]))
        * 180
        / np.pi
    )
    rot = [
        mouse_rot_y
        + pitch_angle * (np.abs(180 - mouse_rot_x) - 90) / 90
        - roll_angle * (np.abs(-np.abs(-90 + mouse_rot_x) + 180) - 90) / 90,
        roll_angle * (np.abs(180 - mouse_rot_x) - 90) / 90
        + pitch_angle * (np.abs(-np.abs(-90 + mouse_rot_x) + 180) - 90) / 90,
        mouse_rot_x,
    ]
    shift = [
        750 + mouse_drag_x * drag_sensitivity,
        400 - mouse_drag_y * drag_sensitivity,
    ]
    suspension_draw(sus_three, window, rot, scale, shift)
    suspension_draw(sus_four, window, rot, scale, shift)
    suspension_draw(sus_one, window, rot, scale, shift)
    suspension_draw(sus_two, window, rot, scale, shift)

    steering_draw(steer_front, SALMON, window, rot, scale, shift)

    pygame.display.flip()
    fpsClock.tick(FPS)

unresult = np.delete(unresult, 0, 0)
unresult = np.delete(unresult, 0, 0)
unresult2 = np.delete(unresult2, 0, 0)
unresult2 = np.delete(unresult2, 0, 0)

unresult = unresult.round(decimals=5)
unresult2 = unresult2.round(decimals=5)

unresult = np.transpose(unresult)
unresult2 = np.transpose(unresult2)

print("FRONT " +" LR: " + str(max(np.abs(unresult[0])))+ " LF: " + str(max(np.abs(unresult[1])))+" UR: " + str(max(np.abs(unresult[2])))+
      " UF: " + str(max(np.abs(unresult[3])))+" TIE: " + str(max(np.abs(unresult[4])))+" NORMAL: " + str(max(np.abs(unresult[5]))))
print("REAR " + " LR: " + str(max(np.abs(unresult2[0])))+ " LF: " + str(max(np.abs(unresult2[1])))+" UR: " + str(max(np.abs(unresult2[2])))+
      " UF: " + str(max(np.abs(unresult2[3])))+" TIE: " + str(max(np.abs(unresult2[4])))+" NORMAL: " + str(max(np.abs(unresult2[5]))))
# print(unresult)
plt.style.use('tableau-colorblind10')
data_length = unresult.shape[0]  # Assuming unresult is a 2D array with shape (num_data_points, num_variables)
plt.plot(np.transpose(unresult), linewidth=3)
plt.legend(["LR", "LF", "UR", "UF", "TIE", "NORMAL"])
plt.title(front_title)
plt.suptitle(front_subtitle)
plt.xlabel("Simulation Sweep Position")
plt.ylabel("Force (N)")
plt.grid(True)
plt.ylim(bottom=np.min(unresult), top=np.max(unresult))  # Adjusted for the entire dataset
plt.xlim(left = 0, right=unresult.shape[1])
plt.show()
plt.grid()
plt.close()
plt.plot(np.transpose(unresult2), linewidth=3)
plt.legend(["LR", "LF", "UR", "UF", "TIE", "NORMAL"])
plt.title(rear_title)
plt.suptitle(rear_subtitle)
plt.xlabel("Simulation Sweep Position")
plt.ylabel("Force (N)")
plt.grid(True)
plt.ylim(bottom=np.min(unresult), top=np.max(unresult))  # Adjusted for the entire dataset
plt.xlim(left = 0, right=unresult.shape[1])
plt.show()
plt.close()
print("Program Complete")
pygame.quit()
sys.exit()
