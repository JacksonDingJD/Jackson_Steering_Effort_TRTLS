import numpy as np
from scipy.spatial.transform import Rotation as R

import OpenGL
from OpenGL.GL import *
from OpenGL.GLU import *

circle_segs = 32
sector_angle = 2 * np.pi / circle_segs

class Mesh:
    def __init__(self):
        self.lines = []
        self.circs = []

    def add_segment(self, a, b):
        self.lines.append(a)
        self.lines.append(b)

    def add_circle(self, c, n, r):
        self.circs.append((np.asarray(c), np.asarray(n), r))

    def draw(self):
        glBegin(GL_LINES)
        for vert in self.lines:
            glVertex4fv((*vert, 1))
        glEnd()
        
        for (c, n, r) in self.circs:
            glBegin(GL_LINE_STRIP)
            rot = R.from_mrp(np.tan(sector_angle / 4) * n).as_matrix()
            tangent = get_perp(n) * r
            for _ in range(circle_segs+1):
                glVertex4fv((*(c + tangent), 1))
                tangent = np.dot(rot, tangent)
            glEnd()

def get_perp(n):
    res = np.cross(n, np.array([1, 0, 0]))
    l = np.linalg.norm(res)
    return res / l if l else np.array([0, 1, 0])
    
def build_cube():
    vertices= (
        (1, -1, -1),
        (1, 1, -1),
        (-1, 1, -1),
        (-1, -1, -1),
        (1, -1, 1),
        (1, 1, 1),
        (-1, -1, 1),
    (-1, 1, 1)
    )

    edges = (
        (0,1),
        (0,3),
        (0,4),
        (2,1),
        (2,3),
        (2,7),
        (6,3),
        (6,4),
        (6,7),
        (5,1),
        (5,4),
        (5,7)
    )

    mesh = Mesh()
    
    for edge in edges:
        mesh.add_segment(vertices[edge[0]], vertices[edge[1]])

    return mesh

def build_circles():
    mesh = Mesh()
    mesh.add_circle((0, 0, 0), (0, 1, 0), 0.2)
    mesh.add_circle((-0.2, 0.3, 0.5), (0.5, 0.5, 1), 0.3)
    return mesh