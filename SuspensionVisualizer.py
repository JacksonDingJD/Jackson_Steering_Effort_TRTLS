import pygame

from Graphics import *


def suspension_draw(suspension, window, rot, scale, shift):
    # control Arms drawing
    pygame.draw.line(window, SKY, suspension.UF_Attach.view(rot, scale, shift),
                     suspension.UF_Attach.view(rot, scale, shift) + suspension.UF_Arm.view(rot, scale, [0, 0]), width=5)
    pygame.draw.line(window, SKY, suspension.LF_Attach.view(rot, scale, shift),
                     suspension.LF_Attach.view(rot, scale, shift) + suspension.LF_Arm.view(rot, scale, [0, 0]), width=5)
    # Push-rod drawing
    if suspension.push_pull == 'push' or suspension.push_pull == 'ps':
        pygame.draw.line(window, SALMON,
                         suspension.LR_Attach.view(
                             rot, scale, shift) + suspension.LR_Arm.view(rot, scale, [0, 0])
                         + suspension.PR_Offset.view(rot, scale, [0, 0]),
                         suspension.LR_Attach.view(
                             rot, scale, shift) + suspension.LR_Arm.view(rot, scale, [0, 0])
                         + suspension.PR_Offset.view(rot, scale, [0, 0]) - suspension.PR_Arm.view(rot, scale, [0, 0]),
                         width=5)
    else:
        pygame.draw.line(window, SALMON,
                         suspension.UR_Attach.view(
                             rot, scale, shift) + suspension.UR_Arm.view(rot, scale, [0, 0])
                         + suspension.PR_Offset.view(rot, scale, [0, 0]),
                         suspension.UR_Attach.view(
                             rot, scale, shift) + suspension.UR_Arm.view(rot, scale, [0, 0])
                         + suspension.PR_Offset.view(rot, scale, [0, 0]) - suspension.PR_Arm.view(rot, scale, [0, 0]),
                         width=5)
    # Rocker Drawing
    pygame.draw.line(window, WHITE, suspension.Rocker_Attach.view(rot, scale, shift),
                     suspension.Rocker_Attach.view(rot, scale, shift) + suspension.Rocker_S_Arm.view(rot, scale,
                                                                                                     [0, 0]), width=5)
    pygame.draw.line(window, WHITE, suspension.Rocker_Attach.view(rot, scale, shift),
                     suspension.Rocker_Attach.view(rot, scale, shift) + suspension.Rocker_PR_Arm.view(rot, scale,
                                                                                                      [0, 0]), width=5)
    pygame.draw.line(window, WHITE,
                     suspension.Rocker_Attach.view(rot, scale, shift) + suspension.Rocker_S_Arm.view(rot, scale,
                                                                                                     [0, 0]),
                     suspension.Rocker_Attach.view(rot, scale, shift) + suspension.Rocker_PR_Arm.view(rot, scale,
                                                                                                      [0, 0]), width=5)
    # more control Arms drawing
    pygame.draw.line(window, SKY, suspension.UR_Attach.view(rot, scale, shift),
                     suspension.UR_Attach.view(rot, scale, shift) + suspension.UR_Arm.view(rot, scale, [0, 0]), width=5)

    pygame.draw.line(window, SKY, suspension.LR_Attach.view(rot, scale, shift),
                     suspension.LR_Attach.view(rot, scale, shift) + suspension.LR_Arm.view(rot, scale, [0, 0]), width=5)
    # upright drawing
    pygame.draw.line(window, LIME,
                     suspension.LR_Attach.view(
                         rot, scale, shift) + suspension.LR_Arm.view(rot, scale, [0, 0]),
                     suspension.LR_Attach.view(
                         rot, scale, shift) + suspension.LR_Arm.view(rot, scale, [0, 0])
                     - suspension.Upright_Arm.view(rot, scale, [0, 0]), width=5)
    # push-rod offset drawing
    if suspension.push_pull == 'push' or suspension.push_pull == 'ps':
        pygame.draw.line(window, SKY,
                         suspension.LR_Attach.view(
                             rot, scale, shift) + suspension.LR_Arm.view(rot, scale, [0, 0]),
                         suspension.LR_Attach.view(
                             rot, scale, shift) + suspension.LR_Arm.view(rot, scale, [0, 0])
                         + suspension.PR_Offset.view(rot, scale, [0, 0]), width=5)
    else:
        pygame.draw.line(window, SKY,
                         suspension.UR_Attach.view(
                             rot, scale, shift) + suspension.UR_Arm.view(rot, scale, [0, 0]),
                         suspension.UR_Attach.view(
                             rot, scale, shift) + suspension.UR_Arm.view(rot, scale, [0, 0])
                         + suspension.PR_Offset.view(rot, scale, [0, 0]), width=5)

    # Spring drawing
    pygame.draw.line(window, GOLD, suspension.S_Attach.view(rot, scale, shift),
                     suspension.S_Attach.view(rot, scale, shift) + suspension.S_Arm.view(rot, scale, [0, 0]), width=14)

    # Tie drawing

    pygame.draw.line(window, WHITE, suspension.Tie_Rack_Direction.view(rot, scale, shift),
                     suspension.Tie_Rack_Direction.view(rot, scale, shift) +
                     suspension.Tie.view(rot, scale, [0, 0]), width=5)
    pygame.draw.line(window, LIME, suspension.LR_Attach.view(rot, scale, shift) +
                     suspension.LR_Arm.view(
                         rot, scale, [0, 0]) - suspension.Spindle.view(rot, scale, [0, 0]),
                     suspension.LR_Attach.view(
                         rot, scale, shift) + suspension.LR_Arm.view(rot, scale, [0, 0])
                     + suspension.Tie_Upright.view(rot, scale, [0, 0]), width=5)

    # Tire position drawing
    pygame.draw.line(window, LIME, suspension.LR_Attach.view(rot, scale, shift) +
                     suspension.LR_Arm.view(
                         rot, scale, [0, 0]) - suspension.Spindle.view(rot, scale, [0, 0]),
                     suspension.Tire.view(rot, scale, shift), width=5)
