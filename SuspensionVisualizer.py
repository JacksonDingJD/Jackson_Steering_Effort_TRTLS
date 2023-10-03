import pygame

from Graphics import *
from Suspension import *


def suspension_draw(suspension, angle, Rack, window, rot, scale, shift, iterations):
    UF_attach, UR_attach, LF_attach, LR_attach, Rocker_attach, S_Attach, Tie_Attach, push_pull = suspension.calculate_attach_pos()
    LR_arm, LF_arm, UR_arm, UF_arm, PR_Offset, Upright_arm, PR_arm, Rocker_S_arm, Rocker_PR_arm, S_arm, Tie, Tie_Upright = suspension.calculate_arm_pos(
        angle, Rack, iterations)

    # control arms drawing
    pygame.draw.line(window, SKY, UF_attach.view(rot, scale, shift),
                     UF_attach.view(rot, scale, shift) + UF_arm.view(rot, scale, [0, 0]), width=5)
    pygame.draw.line(window, GREY, LF_attach.view(rot, scale, shift),
                     LF_attach.view(rot, scale, shift) + LF_arm.view(rot, scale, [0, 0]), width=5)
    # Push-rod drawing
    if push_pull == 'push' or push_pull == 'ps':
        pygame.draw.line(window, SALMON, LR_attach.view(rot, scale, shift) + LR_arm.view(rot, scale, [0, 0])
                         + PR_Offset.view(rot, scale, [0, 0]),
                         LR_attach.view(rot, scale, shift) + LR_arm.view(rot, scale, [0, 0])
                         + PR_Offset.view(rot, scale, [0, 0]) - PR_arm.view(rot, scale, [0, 0]), width=5)
    else:
        pygame.draw.line(window, SALMON, UR_attach.view(rot, scale, shift) + UR_arm.view(rot, scale, [0, 0])
                         + PR_Offset.view(rot, scale, [0, 0]),
                         UR_attach.view(rot, scale, shift) + UR_arm.view(rot, scale, [0, 0])
                         + PR_Offset.view(rot, scale, [0, 0]) - PR_arm.view(rot, scale, [0, 0]), width=5)
    # Rocker Drawing
    pygame.draw.line(window, WHITE, Rocker_attach.view(rot, scale, shift),
                     Rocker_attach.view(rot, scale, shift) + Rocker_S_arm.view(rot, scale, [0, 0]), width=5)
    pygame.draw.line(window, WHITE, Rocker_attach.view(rot, scale, shift),
                     Rocker_attach.view(rot, scale, shift) + Rocker_PR_arm.view(rot, scale, [0, 0]), width=5)
    pygame.draw.line(window, WHITE, Rocker_attach.view(rot, scale, shift) + Rocker_S_arm.view(rot, scale, [0, 0]),
                     Rocker_attach.view(rot, scale, shift) + Rocker_PR_arm.view(rot, scale, [0, 0]), width=5)
    # more control arms drawing
    pygame.draw.line(window, SKY, UR_attach.view(rot, scale, shift),
                     UR_attach.view(rot, scale, shift) + UR_arm.view(rot, scale, [0, 0]), width=5)

    pygame.draw.line(window, GREY, LR_attach.view(rot, scale, shift),
                     LR_attach.view(rot, scale, shift) + LR_arm.view(rot, scale, [0, 0]), width=5)
    # upright drawing
    pygame.draw.line(window, ORCHID, LR_attach.view(rot, scale, shift) + LR_arm.view(rot, scale, [0, 0]),
                     LR_attach.view(rot, scale, shift) + LR_arm.view(rot, scale, [0, 0])
                     - Upright_arm.view(rot, scale, [0, 0]), width=5)
    # push-rod offset drawing
    if push_pull == 'push' or push_pull == 'ps':
        pygame.draw.line(window, LIME, LR_attach.view(rot, scale, shift) + LR_arm.view(rot, scale, [0, 0]),
                         LR_attach.view(rot, scale, shift) + LR_arm.view(rot, scale, [0, 0])
                         + PR_Offset.view(rot, scale, [0, 0]), width=5)
    else:
        pygame.draw.line(window, LIME, UR_attach.view(rot, scale, shift) + UR_arm.view(rot, scale, [0, 0]),
                         UR_attach.view(rot, scale, shift) + UR_arm.view(rot, scale, [0, 0])
                         + PR_Offset.view(rot, scale, [0, 0]), width=5)

    # Spring drawing
    pygame.draw.line(window, GOLD, S_Attach.view(rot, scale, shift),
                     S_Attach.view(rot, scale, shift) + S_arm.view(rot, scale, [0, 0]), width=14)

    # Tie drawing

    pygame.draw.line(window, WHITE, Rack.view(rot, scale, shift), Rack.view(rot, scale, shift) +
                     Tie.view(rot, scale, [0, 0]), width=5)
    pygame.draw.line(window, LIME, LR_attach.view(rot, scale, shift) + LR_arm.view(rot, scale, [0, 0])-Upright_arm.view(rot, scale/2, [0,0]),
                     LR_attach.view(rot, scale, shift) + LR_arm.view(rot, scale, [0, 0])
                     + Tie_Upright.view(rot, scale, [0, 0]), width=5)
    return LF_attach.cart() + LF_arm.cart()
