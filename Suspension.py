import scipy.optimize as opt

from Vector import *
from Graphics import *
Xaxis = Vec('c', [1, 0, 0])
Yaxis = Vec('c', [0, 1, 0])
Zaxis = Vec('c', [0, 0, 1])


# CA for control arm, PR for push/pull rod, S for spring,  U/L for upper/lower, F/R for forwards rewards
# using global coords, with 0,0,0 to be coordinated in CAD, should be based on some point in the chassis
class doubleWishbone:
    def __init__(self, push_pull, geometry, steering):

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
        self.Rocker_Attachment2 = Vec('c', geometry[11])
        self.Tie_Rack_Attachment = Vec('c', geometry[12])
        self.Tie_Upright_Attachment = Vec('c', geometry[13])
        self.Wheel_COM = Vec('c', geometry[14])
        self.Wheel_Spindle = Vec('c', geometry[15])
        # These are the direction of each of the control arms
        self.CA_UF_Direction = Vec(
            'c', self.CA_U_Upright_Attachment.cart() - self.CA_UF_Chassis_Attachment.cart())
        self.CA_UR_Direction = Vec(
            'c', self.CA_U_Upright_Attachment.cart() - self.CA_UR_Chassis_Attachment.cart())
        self.CA_LF_Direction = Vec(
            'c', self.CA_L_Upright_Attachment.cart() - self.CA_LF_Chassis_Attachment.cart())
        self.CA_LR_Direction = Vec(
            'c', self.CA_L_Upright_Attachment.cart() - self.CA_LR_Chassis_Attachment.cart())
        # Pull/Push-rod, Rocker, and Spring direction
        self.Rocker_Rotation = Vec('c', self.Rocker_Attachment2.cart(
        ) - self.Rocker_Attachment.cart()).normalize()

        self.PR_Direction = Vec(
            'c', self.PR_Upright_Attachment.cart() - self.PR_Rocker_Attachment.cart())
        self.S_Direction = Vec(
            'c', self.S_Chassis_Attachment.cart() - self.S_Rocker_Attachment.cart())
        self.Rocker_S_Direction = Vec(
            'c', self.S_Rocker_Attachment.cart() - self.Rocker_Attachment.cart())
        self.Rocker_PR_Direction = Vec(
            'c', self.PR_Rocker_Attachment.cart() - self.Rocker_Attachment.cart())
        if self.push_pull == 'pull' or self.push_pull == 'pl':
            self.PR_Attachment_Offset = Vec('c',
                                            self.PR_Upright_Attachment.cart() - self.CA_UR_Direction.cart() - self.CA_UR_Chassis_Attachment.cart())
        else:
            self.PR_Attachment_Offset = Vec('c',
                                            self.PR_Upright_Attachment.cart() - self.CA_LR_Direction.cart() - self.CA_LR_Chassis_Attachment.cart())
        self.S_Compression = 0

        # Tie-rod direction
        self.Tie_Direction = Vec(
            'c', self.Tie_Upright_Attachment.cart() - self.Tie_Rack_Attachment.cart())
        # the direction of rotation axis of uprights
        self.CA_U_Axis = Vec('c', self.CA_UR_Chassis_Attachment.cart(
        ) - self.CA_UF_Chassis_Attachment.cart())
        self.CA_L_Axis = Vec('c', self.CA_LR_Chassis_Attachment.cart(
        ) - self.CA_LF_Chassis_Attachment.cart())
        self.Upright_Upper_Lower_Attachment_Vector = Vec('c',
                                                         self.CA_U_Upright_Attachment.cart() -
                                                         self.CA_L_Upright_Attachment.cart())  # CAD Upright Vector
        self.Tie_Upright_Attachment_Direction = Vec('c',
                                                    self.Tie_Upright_Attachment.cart() - self.CA_L_Upright_Attachment.cart())
        # Tire COM
        self.Spindle_Ratio = -(Vec('c', (self.Wheel_Spindle.cart()-self.CA_L_Upright_Attachment.cart())).norm(
        ) - self.Upright_Upper_Lower_Attachment_Vector.norm())/self.Upright_Upper_Lower_Attachment_Vector.norm()
        self.Tire_Direction = Vec('c',
                                  self.Wheel_COM.cart() - self.CA_LF_Direction.cart() - self.CA_LF_Chassis_Attachment.cart())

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
        self.steering = steering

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
        self.S_Compression_Previous = None
        self.PR_Force = None
        self.Tire_Angle = None
        self.Tire = None
        self.LR_Force = None
        self.LF_Force = None
        self.UR_Force = None
        self.UF_Force = None
        self.Tie_Force = None
        self.norm_force = None
        self.Tie_Rack_Directione = None
    # setting outputs

    def update_arm_pos(self, lower_control_arm_angle, iterations):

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
                                     bounds=(self.set_min_rocker_angle,
                                             self.set_max_rocker_angle),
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
            Upright_Vector = Vec(
                'c', L_Upright_Pos.cart() - U_Upright_Pos.cart())
            return abs(Upright_Vector.norm() - self.Upright_Upper_Lower_Attachment_Vector.norm())

        result = opt.minimize_scalar(find_error_upright, method='bounded',
                                     bounds=(self.set_min_angle,
                                             self.set_max_angle),
                                     options={'maxiter': iterations})
        upper_control_arm_angle = result.x
        U_Upright_Pos = Vec('c', self.CA_UR_Chassis_Attachment.cart() + self.CA_UR_Direction.rotate(
            self.CA_U_Axis.normalize(),
            upper_control_arm_angle).cart())
        Upright_Vector = Vec('c', L_Upright_Pos.cart() - U_Upright_Pos.cart())

        S_Vector = Vec('c', self.Rocker_S_Direction.rotate(self.Rocker_Rotation.normalize(),
                                                           rocker_angle).cart() + self.Rocker_Attachment.cart() -
                       self.S_Chassis_Attachment.cart())
        self.S_Compression_Previous = self.S_Compression
        self.S_Compression = self.S_Direction.norm() - S_Vector.norm()

        # steering stuff below

        Tie_Upright_Vector = self.Tie_Upright_Attachment_Direction.rotate(
            Xaxis, 180 - Upright_Vector.sph()[1])

        if (np.abs(self.steering.Rack_R_Position.cart()[0] - self.Tie_Rack_Attachment.cart()[0]) > np.abs(self.steering.Rack_L_Position.cart()[0] - self.Tie_Rack_Attachment.cart()[0])):
            self.Tie_Rack_Direction = self.steering.Rack_L_Position
        else:
            self.Tie_Rack_Direction = self.steering.Rack_R_Position

        def find_error_steering(steering_angle):
            Tie_Upright_Pos = Vec('c',
                                  self.CA_LR_Chassis_Attachment.cart() + self.CA_LR_Direction.rotate(
                                      self.CA_L_Axis.normalize(), lower_control_arm_angle).cart()
                                  + Tie_Upright_Vector.rotate(Upright_Vector.normalize(), steering_angle).cart())
            Tie_Vector = Vec('c', Tie_Upright_Pos.cart() -
                             self.Tie_Rack_Direction.cart())
            return abs(Tie_Vector.norm() - self.Tie_Direction.norm())

        result = opt.minimize_scalar(find_error_steering, method='bounded',
                                     bounds=(self.set_min_steering_angle,
                                             self.set_max_steering_angle),
                                     options={'maxiter': iterations})
        steering_angle = result.x

        Tie_Upright_Pos = Vec('c',
                              self.CA_LR_Chassis_Attachment.cart() + self.CA_LR_Direction.rotate(
                                  self.CA_L_Axis.normalize(), lower_control_arm_angle).cart()
                              + Tie_Upright_Vector.rotate(Upright_Vector.normalize(), steering_angle).cart())

        Tie_Vector = Vec('c', Tie_Upright_Pos.cart() -
                         self.Tie_Rack_Direction.cart())
        # output changes
        self.LR_Arm = self.CA_LR_Direction.rotate(
            self.CA_L_Axis.normalize(), lower_control_arm_angle)
        self.LF_Arm = self.CA_LF_Direction.rotate(
            self.CA_L_Axis.normalize(), lower_control_arm_angle)
        self.UR_Arm = self.CA_UR_Direction.rotate(
            self.CA_U_Axis.normalize(), upper_control_arm_angle)
        self.UF_Arm = self.CA_UF_Direction.rotate(
            self.CA_U_Axis.normalize(), upper_control_arm_angle)
        self.PR_Offset = self.PR_Attachment_Offset.rotate(
            self.CA_L_Axis.normalize(), lower_control_arm_angle)
        self.Upright_Arm = Upright_Vector
        self.PR_Arm = PR_Vector
        self.Rocker_S_Arm = self.Rocker_S_Direction.rotate(
            self.Rocker_Rotation.normalize(), rocker_angle)
        self.Rocker_PR_Arm = self.Rocker_PR_Direction.rotate(
            self.Rocker_Rotation.normalize(), rocker_angle)
        self.S_Arm = S_Vector
        self.Tie = Tie_Vector
        self.Spindle = Vec('c', self.Upright_Arm.cart()*self.Spindle_Ratio)
        self.Tie_Upright = Tie_Upright_Vector.rotate(
            Upright_Vector.normalize(), steering_angle)

        self.Tire_Angle = steering_angle
        self.Tire = Vec('c', self.CA_LF_Chassis_Attachment.cart() + self.LF_Arm.cart() +
                        self.Tire_Direction.rotate(Upright_Vector.normalize(), steering_angle).cart())
        return self.LF_Attach.cart() + self.LF_Arm.cart()

    def calculate_forces(self, lateral, longitudinal, braking_torque, tire_rad):
        LR_UVec = self.LR_Arm.normalize()
        UR_UVec = self.UR_Arm.normalize()
        LF_UVec = self.LF_Arm.normalize()
        UF_UVec = self.UF_Arm.normalize()
        Tie_UVec = self.Tie.normalize()
        PR_UVec = self.PR_Arm.normalize()
        shock_speed = (self.S_Compression - self.S_Compression_Previous)*FPS
        if self.push_pull == 'pull' or self.push_pull == 'pl':
            spring_force = self.S_Compression * 35000 + 1000 +shock_speed * \
                1000  # magic number placeholder at the moment
        else:
            spring_force = -self.S_Compression * 35000 -2000 - shock_speed * \
                1000  # magic number placeholder at the moment

        rocker_torque = np.linalg.norm(np.cross(
            self.Rocker_S_Arm.cart(), self.S_Arm.normalize().cart())) * spring_force
        self.PR_Force = rocker_torque / np.linalg.norm(
            np.cross(self.Rocker_PR_Arm.cart(), self.PR_Arm.normalize().cart()))
        # Find radii to COM of Upright-Tire System
        if self.push_pull == 'push' or self.push_pull == 'ps':
            r_PR = Vec('c', self.CA_LR_Chassis_Attachment.cart(
            ) + self.LR_Arm.cart() + self.PR_Offset.cart() - self.Tire.cart())

        else:
            r_PR = Vec('c', self.CA_UR_Chassis_Attachment.cart(
            ) + self.UR_Arm.cart() + self.PR_Offset.cart() - self.Tire.cart())
        r_T = Vec('c', self.LR_Attach.cart() + self.LR_Arm.cart() +
                  self.Tie_Upright.cart() - self.Tire.cart())
        r_LR = Vec('c', self.LR_Attach.cart() +
                   self.LR_Arm.cart() - self.Tire.cart())
        r_LF = Vec('c', self.LF_Attach.cart() +
                   self.LF_Arm.cart() - self.Tire.cart())
        r_UR = Vec('c', self.UR_Attach.cart() +
                   self.UR_Arm.cart() - self.Tire.cart())
        r_UF = Vec('c', self.UF_Attach.cart() +
                   self.UF_Arm.cart() - self.Tire.cart())

        # X Force Balance
        x_forces = np.array(
            [LR_UVec.cart()[0], LF_UVec.cart()[0], UR_UVec.cart()[0], UF_UVec.cart()[0], Tie_UVec.cart()[0], 0])
        x_balance = np.array([lateral - PR_UVec.cart()[0] * self.PR_Force])
        # Y Force Balance
        y_forces = np.array(
            [LR_UVec.cart()[1], LF_UVec.cart()[1], UR_UVec.cart()[1], UF_UVec.cart()[1], Tie_UVec.cart()[1], 0])
        y_balance = np.array(
            [longitudinal - PR_UVec.cart()[1] * self.PR_Force])
        # Z Force Balance
        z_forces = np.array(
            [LR_UVec.cart()[2], LF_UVec.cart()[2], UR_UVec.cart()[2], UF_UVec.cart()[2], Tie_UVec.cart()[2], -1])
        z_balance = np.array([-PR_UVec.cart()[2] * self.PR_Force])

        # X Torque Balance
        x_torques = np.array([np.cross(r_LR.cart(), LR_UVec.cart())[0], np.cross(r_LF.cart(), LF_UVec.cart())[0],
                              np.cross(r_UR.cart(), UR_UVec.cart())[0], np.cross(
                                  r_UF.cart(), UF_UVec.cart())[0],
                              np.cross(r_T.cart(), Tie_UVec.cart())[0], 0])
        x_torque_balance = np.array(
            [-braking_torque * np.cos(self.Tire_Angle*np.pi/180) + lateral*tire_rad*np.sin(self.Tire_Angle*np.pi/180) - np.cross(r_PR.cart(), PR_UVec.cart())[0] * self.PR_Force])
        # Y Torque Balance
        y_torques = np.array([np.cross(r_LR.cart(), LR_UVec.cart())[1], np.cross(r_LF.cart(), LF_UVec.cart())[1],
                              np.cross(r_UR.cart(), UR_UVec.cart())[1], np.cross(
                                  r_UF.cart(), UF_UVec.cart())[1],
                              np.cross(r_T.cart(), Tie_UVec.cart())[1], 0])
        y_torque_balance = np.array(
            [-braking_torque * np.sin(self.Tire_Angle*np.pi/180) + lateral*tire_rad*np.cos(self.Tire_Angle*np.pi/180) - np.cross(r_PR.cart(), PR_UVec.cart())[1] * self.PR_Force])
        # Z Torque Balance

        z_torques = np.array([np.cross(r_LR.cart(), LR_UVec.cart())[2], np.cross(r_LF.cart(), LF_UVec.cart())[2],
                              np.cross(r_UR.cart(), UR_UVec.cart())[2], np.cross(
                                  r_UF.cart(), UF_UVec.cart())[2],
                              np.cross(r_T.cart(), Tie_UVec.cart())[2], 0])
        z_torque_balance = np.array(
            [- np.cross(r_PR.cart(), PR_UVec.cart())[2] * self.PR_Force])
        left_side = np.vstack(
            (x_forces, y_forces, z_forces, x_torques, y_torques, z_torques))
        right_side = np.concatenate(
            (x_balance, y_balance, z_balance, x_torque_balance, y_torque_balance, z_torque_balance), axis=0)
        # print(left_side.round(decimals=5))
        # print(right_side)
        forces = np.linalg.solve(left_side, right_side)
        self.LR_Force = forces[0]
        self.LF_Force = forces[1]
        self.UR_Force = forces[2]
        self.UF_Force = forces[3]
        self.Tie_Force = forces[4]
        self.norm_force = forces[5]
        # print(r_T.cart())
        # print(Tie_UVec.cart())
        # print(self.PR_Force)
        return forces
