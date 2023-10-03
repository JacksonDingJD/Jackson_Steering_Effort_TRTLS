import pygame
import OpenGL
import numpy as np
import glm

from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *

import mesh as mh
from Graphics import *

def draw_mesh():
    mesh = mh.build_circles()
    mesh.draw()

screen_dims = (800, 600)
aspect = screen_dims[0]/screen_dims[1]

fovy = 45
clip_height = np.tan(np.radians(fovy) / 2)

z_near  = 0.1
z_far = 50.0

rot = [290, 0]
shift = [800, 500]
print(pygame.ver)


def main():
    pygame.init()
    xy = (800, 600)
    window = pygame.display.set_mode(screen_dims, DOUBLEBUF|OPENGL)

    glClearColor(0, 0, 0.5, 1)

    gluPerspective(45, (screen_dims[0]/screen_dims[1]), 0.1, 50.0)

    glMatrixMode(GL_MODELVIEW)

    glTranslatef(0.0,0.0,-5)
    glRotatef(rot[0], 1, 0, 0)
    glRotatef(rot[1], 0, 1, 0)
    

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        draw_mesh();
        pygame.display.flip()
        pygame.time.wait(10)
        
main()