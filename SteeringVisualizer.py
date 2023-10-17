import pygame

from Graphics import *
from Vector import *
def steering_draw(steering, colour, window, rot, scale, shift):
    pygame.draw.line(window, colour, steering.Rack_L_Position.view(rot, scale, shift), steering.Rack_R_Position.view(rot, scale, shift), width=2)
