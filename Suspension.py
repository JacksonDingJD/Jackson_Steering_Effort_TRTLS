import scipy.optimize as opt

from Vector import *

Xaxis = Vec('c', [1, 0, 0])
Yaxis = Vec('c', [0, 1, 0])
Zaxis = Vec('c', [0, 0, 1])


# CA for control arm, PR for push/pull rod, S for spring,  U/L for upper/lower, F/R for forwards rewards
# using global coords, with 0,0,0 to be coordinated in CAD, should be based on some point in the chassis
class doubleWishbone:
    def __init__(self, push_pull, geometry):
        self.push_pull = push_pull
        # attachment points at CAD geometry (does not matter where the suspension is actually in its travel)
        self.CA_UF_Chassis_Attachment = Vec('c', geometry[0])
        self.CA_UR_Chassis_Attachment = Vec('c', geometry[1])
        self.CA_LF_Chassis_Attachment = Vec('c', geometry[2])
        self.CA_LR_Chassis_Attachment = Vec('c', geometry[3])
        self.CA_U_Upright_Attachment = Vec('c', geometry[4])
        self.CA_L_Upright_Attachment = Vec('c', geometry[5])
        self.PR_Rocker_Attachment = Vec('c', geometry[6])
        self.PR_Upright_Attachment = Vec('c', geometry[7])
        self.S_Rocker_Attachment = Vec('c', geometry[8])
        self.S_Chassis_Attachment = Vec('c', geometry[9])
        self.Rocker_Attachment = Vec('c', geometry[10])
        self.Rocker_Rotation = Vec('c', geometry[11])
        self.Tie_Rack_Attachment = Vec('c', geometry[12])
        self.Tie_Upright_Attachment = Vec('c', geometry[13])
        # These are the direction of each of the control arms
        self.CA_UF_Direction = Vec('c', self.CA_U_Upright_Attachment.cart() - self.CA_UF_Chassis_Attachment.cart())
        self.CA_UR_Direction = Vec('c', self.CA_U_Upright_Attachment.cart() - self.CA_UR_Chassis_Attachment.cart())
        self.CA_LF_Direction = Vec('c', self.CA_L_Upright_Attachment.cart() - self.CA_LF_Chassis_Attachment.cart())
        self.CA_LR_Direction = Vec('c', self.CA_L_Upright_Attachment.cart() - self.CA_LR_Chassis_Attachment.cart())
        # Pull/Push-rod, Rocker, and Spring direction
        self.PR_Direction = Vec('c', self.PR_Upright_Attachment.cart() - self.PR_Rocker_Attachment.cart())
        self.S_Direction = Vec('c', self.S_Chassis_Attachment.cart() - self.S_Rocker_Attachment.cart())
        self.Rocker_S_Direction = Vec('c', self.S_Rocker_Attachment.cart() - self.Rocker_Attachment.cart())
        self.Rocker_PR_Direction = Vec('c', self.PR_Rocker_Attachment.cart() - self.Rocker_Attachment.cart())
        if self.push_pull == 'pull' or self.push_pull == 'pl':
            self.PR_Attachment_Offset = Vec('c',
                                            self.PR_Upright_Attachment.cart() - self.CA_UR_Direction.cart() - self.CA_UR_Chassis_Attachment.cart())
        else:
            self.PR_Attachment_Offset = Vec('c',
                                            self.PR_Upright_Attachment.cart() - self.CA_LR_Direction.cart() - self.CA_LR_Chassis_Attachment.cart())

        # Tie-rod direction
        self.Tie_Direction = Vec('c', self.Tie_Upright_Attachment.cart() - self.Tie_Rack_Attachment.cart())
        # the direction of rotation axis of uprights
        self.CA_U_Axis = Vec('c', self.CA_UR_Chassis_Attachment.cart() - self.CA_UF_Chassis_Attachment.cart())
        self.CA_L_Axis = Vec('c', self.CA_LR_Chassis_Attachment.cart() - self.CA_LF_Chassis_Attachment.cart())
        self.Upright_Upper_Lower_Attachment_Vector = Vec('c',
                                                         self.CA_U_Upright_Attachment.cart() -
                                                         self.CA_L_Upright_Attachment.cart())  # CAD Upright Vector
        self.Tie_Upright_Attachment_Direction = Vec('c',
                                                    self.Tie_Upright_Attachment.cart() - self.CA_L_Upright_Attachment.cart())
        self.set_min_angle = -20
        self.set_max_angle = 20
        self.set_min_rocker_angle = -50
        self.set_max_rocker_angle = 50
        self.set_min_steering_angle = -80
        self.set_max_steering_angle = 80
        # fixed outputs
        self.UF_Attach = self.CA_UF_Chassis_Attachment
        self.UR_Attach = self.CA_UR_Chassis_Attachment
        self.LF_Attach = self.CA_LF_Chassis_Attachment
        self.LR_Attach = self.CA_LR_Chassis_Attachment
        self.Rocker_Attach = self.Rocker_Attachment
        self.S_Attach = self.S_Chassis_Attachment
        self.Tie_Attach = self.Tie_Rack_Attachment
        # self.push_pull
        # Dynamic outputs
        self.LR_Arm = None
        self.LF_Arm = None
        self.UR_Arm = None
        self.UF_Arm = None
        self.PR_Offset = None
        self.Upright_Arm = None
        self.PR_Arm = None
        self.Rocker_S_Arm = None
        self.Rocker_PR_Arm = None
        self.S_Arm = None
        self.Tie = None
        self.Tie_Upright = None
        self.Rack_Attach = None

    # setting outputs
    def update_arm_pos(self, lower_control_arm_angle, rack, iterations):

        L_Upright_Pos = Vec('c', self.CA_LR_Chassis_Attachment.cart() + self.CA_LR_Direction.rotate(
            self.CA_L_Axis.normalize(),
            lower_control_arm_angle).cart())

        if self.push_pull == 'pull' or self.push_pull == 'pl':
            PR_Upright_Pos = Vec('c', self.CA_UR_Chassis_Attachment.cart() + self.CA_UR_Direction.rotate(
                self.CA_U_Axis.normalize(), lower_control_arm_angle).cart() + self.PR_Attachment_Offset.rotate(
                self.CA_U_Axis.normalize(), lower_control_arm_angle).cart())
        else:
            PR_Upright_Pos = Vec('c', self.CA_LR_Chassis_Attachment.cart() + self.CA_LR_Direction.rotate(
                self.CA_L_Axis.normalize(), lower_control_arm_angle).cart() + self.PR_Attachment_Offset.rotate(
                self.CA_L_Axis.normalize(), lower_control_arm_angle).cart())

        def find_error_rocker(rocker_angle):
            PR_Rocker_Pos = Vec('c',
                                self.Rocker_Attachment.cart() + self.Rocker_PR_Direction.rotate(
                                    self.Rocker_Rotation.normalize(), rocker_angle).cart())
            PR_Vector = Vec('c', PR_Upright_Pos.cart() - PR_Rocker_Pos.cart())
            return abs(PR_Vector.norm() - self.PR_Direction.norm())

        result = opt.minimize_scalar(find_error_rocker, method='bounded',
                                     bounds=(self.set_min_rocker_angle, self.set_max_rocker_angle),
                                     options={'maxiter': iterations})
        rocker_angle = result.x

        PR_Rocker_Pos = Vec('c',
                            self.Rocker_Attachment.cart() + self.Rocker_PR_Direction.rotate(
                                self.Rocker_Rotation.normalize(), rocker_angle).cart())
        PR_Vector = Vec('c', PR_Upright_Pos.cart() - PR_Rocker_Pos.cart())

        def find_error_upright(upper_control_arm_angle):
            U_Upright_Pos = Vec('c', self.CA_UR_Chassis_Attachment.cart() + self.CA_UR_Direction.rotate(
                self.CA_U_Axis.normalize(),
                upper_control_arm_angle).cart())
            Upright_Vector = Vec('c', L_Upright_Pos.cart() - U_Upright_Pos.cart())
            return abs(Upright_Vector.norm() - self.Upright_Upper_Lower_Attachment_Vector.norm())

        result = opt.minimize_scalar(find_error_upright, method='bounded',
                                     bounds=(self.set_min_angle, self.set_max_angle),
                                     options={'maxiter': iterations})
        upper_control_arm_angle = result.x
        U_Upright_Pos = Vec('c', self.CA_UR_Chassis_Attachment.cart() + self.CA_UR_Direction.rotate(
            self.CA_U_Axis.normalize(),
            upper_control_arm_angle).cart())
        Upright_Vector = Vec('c', L_Upright_Pos.cart() - U_Upright_Pos.cart())

        S_Vector = Vec('c', self.Rocker_S_Direction.rotate(self.Rocker_Rotation.normalize(),
                                                           rocker_angle).cart() + self.Rocker_Attachment.cart() -
                       self.S_Chassis_Attachment.cart())

        S_compression = self.S_Direction.norm() - S_Vector.norm()

        # steering stuff below

        Tie_Upright_Vector = self.Tie_Upright_Attachment_Direction.rotate(Xaxis, 180 - Upright_Vector.sph()[1])
        Tie_Rack_Direction = rack

        def find_error_steering(steering_angle):
            Tie_Upright_Pos = Vec('c',
                                  self.CA_LR_Chassis_Attachment.cart() + self.CA_LR_Direction.rotate(
                                      self.CA_L_Axis.normalize(), lower_control_arm_angle).cart()
                                  + Tie_Upright_Vector.rotate(Upright_Vector.normalize(), steering_angle).cart())
            Tie_Vector = Vec('c', Tie_Upright_Pos.cart() - Tie_Rack_Direction.cart())
            return abs(Tie_Vector.norm() - self.Tie_Direction.norm())

        result = opt.minimize_scalar(find_error_steering, method='bounded',
                                     bounds=(self.set_min_steering_angle, self.set_max_steering_angle),
                                     options={'maxiter': iterations})
        steering_angle = result.x

        Tie_Upright_Pos = Vec('c',
                              self.CA_LR_Chassis_Attachment.cart() + self.CA_LR_Direction.rotate(
                                  self.CA_L_Axis.normalize(), lower_control_arm_angle).cart()
                              + Tie_Upright_Vector.rotate(Upright_Vector.normalize(), steering_angle).cart())

        Tie_Vector = Vec('c', Tie_Upright_Pos.cart() - Tie_Rack_Direction.cart())
        # output changes
        self.LR_Arm = self.CA_LR_Direction.rotate(self.CA_L_Axis.normalize(), lower_control_arm_angle)
        self.LF_Arm = self.CA_LF_Direction.rotate(self.CA_L_Axis.normalize(), lower_control_arm_angle)
        self.UR_Arm = self.CA_UR_Direction.rotate(self.CA_U_Axis.normalize(), upper_control_arm_angle)
        self.UF_Arm = self.CA_UF_Direction.rotate(self.CA_U_Axis.normalize(), upper_control_arm_angle)
        self.PR_Offset = self.PR_Attachment_Offset.rotate(self.CA_L_Axis.normalize(), lower_control_arm_angle)
        self.Upright_Arm = Upright_Vector
        self.PR_Arm = PR_Vector
        self.Rocker_S_Arm = self.Rocker_S_Direction.rotate(self.Rocker_Rotation.normalize(), rocker_angle)
        self.Rocker_PR_Arm = self.Rocker_PR_Direction.rotate(self.Rocker_Rotation.normalize(), rocker_angle)
        self.S_Arm = S_Vector
        self.Tie = Tie_Vector
        self.Tie_Upright = Tie_Upright_Vector.rotate(Upright_Vector.normalize(), steering_angle)
        self.Rack_Attach = rack
        return self.LF_Attach.cart() + self.LF_Arm.cart()
def calculate_forces(self, normal, lateral, longitudinal):
