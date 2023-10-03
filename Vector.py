import numpy as np


class Vec:
    # x, y, z, radius, theta, phi
    def __init__(self, vec_type, coords):
        if vec_type == 'c' or vec_type == 'C':  # cartesian
            self.x = coords[0]
            self.y = coords[1]
            self.z = coords[2]
            self.r = np.sqrt(self.x * self.x + self.y * self.y + self.z * self.z)
            self.theta = np.arccos(self.z / self.r) * 180 / np.pi  # to degrees
            self.phi = np.arctan2(self.y, self.x) * 180 / np.pi

        elif vec_type == 's' or vec_type == 'S':  # spherical
            self.r = coords[0]
            self.theta = coords[1] * np.pi / 180  # to radian
            self.phi = coords[2] * np.pi / 180
            self.x = self.r * np.sin(self.theta) * np.cos(self.phi)
            self.y = self.r * np.sin(self.theta) * np.sin(self.phi)
            self.z = self.r * np.cos(self.theta)

    def norm(self):
        return self.r

    def cart(self):
        return np.array([self.x, self.y, self.z])

    def sph(self):
        return np.array([self.r, self.theta, self.phi])

    def normalize(self):
        return Vec("c", np.divide([self.x, self.y, self.z], self.r))

    def rotate(self, vector, angle):  # degrees only
        rad = angle * np.pi / 180
        cr = np.cos(rad)
        sr = np.sin(rad)
        x, y, z = vector.cart()[0], vector.cart()[1], vector.cart()[2]
        rot_matrix = np.array([[cr + x * x * (1 - cr), x * y * (1 - cr) - z * sr, x * z * (1 - cr) + y * sr],
                               [y * x * (1 - cr) + z * sr, cr + y * y * (1 - cr), y * z * (1 - cr) - x * sr],
                               [z * x * (1 - cr) - y * sr, z * y * (1 - cr) + x * sr, cr + z * z * (1 - cr)]])
        return Vec("c", np.matmul(rot_matrix, self.cart()))

    def view(self, rot, scaling, shift):
        a = rot[0] * np.pi / 180
        b = rot[1] * np.pi / 180
        c = rot[2] * np.pi / 180
        rot1 = np.array([[1, 0, 0], [0, np.cos(a), np.sin(a)], [0, -np.sin(a), np.cos(a)]])
        rot2 = np.array([[np.cos(b), 0, -np.sin(b)], [0, 1, 0], [np.sin(b), 0, np.cos(b)]])
        rot3 = np.array([[np.cos(c), -np.sin(c), 0], [np.sin(c), np.cos(c), 0], [0, 0, 1]])
        result = np.matmul(rot3, self.cart())
        result = np.matmul(rot2, result)
        result = np.matmul(rot1, result)
        result = np.array([result[0] * scaling + shift[0], -result[1] * scaling + shift[1]])
        return result
# everything else, vector multiplication, etc. is not part of the vector class and to be done in numpy
