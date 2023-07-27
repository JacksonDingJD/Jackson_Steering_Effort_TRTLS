import pygame

from Graphics import *
from Vector import *


def body_draw(susfl, susfr, susbl, susbr, colour, window, rot, scale, shift):
    pygame.draw.line(window, colour, Vec('c', susfl[0]).view(rot, scale, shift),
                     Vec('c', susfr[0]).view(rot, scale, shift), width=2)
    pygame.draw.line(window, colour, Vec('c', susbl[1]).view(rot, scale, shift),
                     Vec('c', susbr[1]).view(rot, scale, shift), width=2)
    pygame.draw.line(window, colour, Vec('c', susfl[2]).view(rot, scale, shift),
                     Vec('c', susfr[2]).view(rot, scale, shift), width=2)
    pygame.draw.line(window, colour, Vec('c', susbl[3]).view(rot, scale, shift),
                     Vec('c', susbr[3]).view(rot, scale, shift), width=2)
    pygame.draw.line(window, colour, Vec('c', susfl[0]).view(rot, scale, shift),
                     Vec('c', susfl[2]).view(rot, scale, shift), width=2)
    pygame.draw.line(window, colour, Vec('c', susfr[0]).view(rot, scale, shift),
                     Vec('c', susfr[2]).view(rot, scale, shift), width=2)
    pygame.draw.line(window, colour, Vec('c', susbl[1]).view(rot, scale, shift),
                     Vec('c', susbl[3]).view(rot, scale, shift), width=2)
    pygame.draw.line(window, colour, Vec('c', susbr[1]).view(rot, scale, shift),
                     Vec('c', susbr[3]).view(rot, scale, shift), width=2)
    pygame.draw.line(window, colour, Vec('c', susfl[0]).view(rot, scale, shift),
                     Vec('c', susbl[1]).view(rot, scale, shift), width=2)
    pygame.draw.line(window, colour, Vec('c', susfr[0]).view(rot, scale, shift),
                     Vec('c', susbr[1]).view(rot, scale, shift), width=2)
    pygame.draw.line(window, colour, Vec('c', susfl[2]).view(rot, scale, shift),
                     Vec('c', susbl[3]).view(rot, scale, shift), width=2)
    pygame.draw.line(window, colour, Vec('c', susfr[2]).view(rot, scale, shift),
                     Vec('c', susbr[3]).view(rot, scale, shift), width=2)
