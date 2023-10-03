import pygame

from Graphics import *
from Vector import *
def steering_draw(steering, steering_angle, colour, window, rot, scale, shift):
    Rack_L, Rack_R = steering.calculate_rack_position(steering_angle)
    pygame.draw.line(window, colour, Rack_L.view(rot, scale, shift), Rack_R.view(rot, scale, shift), width=2)
