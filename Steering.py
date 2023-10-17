import scipy.optimize as opt

from Vector import *
class steering:
    def __init__(self, rack_geometry, ratio):
        self.RACK_L_Tie_Attachment = Vec('c', rack_geometry[0])
        self.RACK_R_Tie_Attachment = Vec('c', rack_geometry[1])
        self.ratio = ratio #ratio is m the rack shifts/degree of steering
        self.Rack_L_Position = None
        self.Rack_R_Position = None
    def calculate_rack_position(self, steering_angle):
        self.Rack_L_Position = Vec('c', self.RACK_L_Tie_Attachment.cart() + [self.ratio*steering_angle, 0, 0])
        self.Rack_R_Position = Vec('c', self.RACK_R_Tie_Attachment.cart() + [self.ratio*steering_angle, 0, 0])
        
