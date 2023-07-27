from Vector import *


# CA for control arm, PR for push/pull rod, S for spring,  U/L for upper/lower, F/R for forwards rewards
# using global coords, with 0,0,0 to be coordinated in CAD, should be based on some point in the chassis
class double_wishbone:
    def __init__(self, left_right, push_pull, geometry):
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
        #self.Tie_Chassis_Attachment = Vec('c', geometry[12])
        #self.Tie_Upright_Attachment = Vec('c', geometry[13])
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
        if self.push_pull=='pull' or self.push_pull =='pl':
            self.PR_Attachment_Offset = Vec('c',
                                            self.PR_Upright_Attachment.cart() - self.CA_UR_Direction.cart() - self.CA_UR_Chassis_Attachment.cart())
        else:
            self.PR_Attachment_Offset = Vec('c',
                                        self.PR_Upright_Attachment.cart() - self.CA_LR_Direction.cart() - self.CA_LR_Chassis_Attachment.cart())
        # the direction of rotation axis of uprights
        self.CA_U_Axis = Vec('c', self.CA_UR_Chassis_Attachment.cart() - self.CA_UF_Chassis_Attachment.cart())
        self.CA_L_Axis = Vec('c', self.CA_LR_Chassis_Attachment.cart() - self.CA_LF_Chassis_Attachment.cart())
        self.Upright_Upper_Lower_Attachment_Vector = Vec('c',
                                                         self.CA_U_Upright_Attachment.cart() -
                                                         self.CA_L_Upright_Attachment.cart())  # CAD Upright Vector
        lower_control_arm_angle = 0
        self.set_min_angle = -20
        self.set_max_angle = 20
        self.set_min_rocker_angle = -50
        self.set_max_rocker_angle = 50

    def calculate_attach_pos(self):
        return self.CA_UF_Chassis_Attachment, self.CA_UR_Chassis_Attachment, self.CA_LF_Chassis_Attachment, \
            self.CA_LR_Chassis_Attachment, self.Rocker_Attachment, self.S_Chassis_Attachment, self.push_pull

    def calculate_arm_pos(self, lower_control_arm_angle, precision):

        upper_control_arm_angle = (self.set_max_angle + self.set_min_angle) / 2
        rocker_angle = (self.set_max_rocker_angle + self.set_min_rocker_angle) / 2
        rocker_jump_size = (self.set_max_rocker_angle - self.set_min_rocker_angle) / 2
        start_jump_size = (self.set_max_angle - self.set_min_angle) / 2
        L_Upright_Pos = Vec('c', self.CA_LR_Chassis_Attachment.cart() + self.CA_LR_Direction.rotate(
            self.CA_L_Axis.normalize(),
            lower_control_arm_angle).cart())
        U_Upright_Pos = Vec('c',
                            self.CA_UR_Chassis_Attachment.cart() + self.CA_UR_Direction.rotate(
                                self.CA_U_Axis.normalize(), upper_control_arm_angle).cart())
        PR_Rocker_Pos = Vec('c', self.Rocker_Attachment.cart() + self.Rocker_PR_Direction.rotate(
            self.Rocker_Rotation.normalize(), rocker_angle).cart())
        if self.push_pull=='pull' or self.push_pull =='pl':
            PR_Upright_Pos = Vec('c', self.CA_UR_Chassis_Attachment.cart() + self.CA_UR_Direction.rotate(
                self.CA_U_Axis.normalize(), lower_control_arm_angle).cart() + self.PR_Attachment_Offset.rotate(
                self.CA_U_Axis.normalize(), lower_control_arm_angle).cart())
        else:
            PR_Upright_Pos = Vec('c', self.CA_LR_Chassis_Attachment.cart() + self.CA_LR_Direction.rotate(
                self.CA_L_Axis.normalize(), lower_control_arm_angle).cart() + self.PR_Attachment_Offset.rotate(
                self.CA_L_Axis.normalize(), lower_control_arm_angle).cart())

        #print(PR_Upright_Pos.cart())
        Upright_Vector = Vec('c', L_Upright_Pos.cart() - U_Upright_Pos.cart())
        PR_Vector = Vec('c', PR_Upright_Pos.cart() - PR_Rocker_Pos.cart())
        try_count=0
        while abs(PR_Vector.norm() - self.PR_Direction.norm()) >= precision:
            #print(PR_Vector.norm())
            #print(self.PR_Direction.norm())
            #print(rocker_angle)
            if PR_Vector.norm() > self.PR_Direction.norm():
                rocker_angle += rocker_jump_size
            else:
                rocker_angle -= rocker_jump_size
            rocker_jump_size /= 2
            PR_Rocker_Pos = Vec('c', self.Rocker_Attachment.cart() + self.Rocker_PR_Direction.rotate(
                self.Rocker_Rotation.normalize(), rocker_angle).cart())
            PR_Vector = Vec('c', PR_Upright_Pos.cart() - PR_Rocker_Pos.cart())
            try_count+=1
            if try_count>=-np.log2(precision):
                try_count=0
                rocker_jump_size = -(self.set_max_rocker_angle - self.set_min_rocker_angle) / 2
                rocker_angle = (self.set_max_rocker_angle + self.set_min_rocker_angle) / 2
                continue
        try_count=0
        while abs(Upright_Vector.norm() - self.Upright_Upper_Lower_Attachment_Vector.norm()) >= precision:
            if Upright_Vector.norm() > self.Upright_Upper_Lower_Attachment_Vector.norm():
                upper_control_arm_angle += start_jump_size
            else:
                upper_control_arm_angle -= start_jump_size
            start_jump_size /= 2
            U_Upright_Pos = Vec('c', self.CA_UR_Chassis_Attachment.cart() + self.CA_UR_Direction.rotate(
                self.CA_U_Axis.normalize(),
                upper_control_arm_angle).cart())
            Upright_Vector = Vec('c', L_Upright_Pos.cart() - U_Upright_Pos.cart())
            #print(upper_control_arm_angle)
            #print(Upright_Vector.norm())
            #print(self.Upright_Upper_Lower_Attachment_Vector.norm())
            try_count+=1
            if try_count>=-np.log2(precision):
                try_count=0
                upper_control_arm_angle = (self.set_max_angle + self.set_min_angle) / 2
                start_jump_size = -(self.set_max_angle - self.set_min_angle) / 2
                continue
        # print(upper_control_arm_angle)
        S_Vector = Vec('c', self.Rocker_S_Direction.rotate(self.Rocker_Rotation.normalize(),
                                                           rocker_angle).cart() + self.Rocker_Attachment.cart() -
                       self.S_Chassis_Attachment.cart())

        S_compression = self.S_Direction.norm() - S_Vector.norm()
        return self.CA_LR_Direction.rotate(self.CA_L_Axis.normalize(),
                                           lower_control_arm_angle), self.CA_LF_Direction.rotate(
            self.CA_L_Axis.normalize(), lower_control_arm_angle), self.CA_UR_Direction.rotate(
            self.CA_U_Axis.normalize(), upper_control_arm_angle), self.CA_UF_Direction.rotate(
            self.CA_U_Axis.normalize(), upper_control_arm_angle), self.PR_Attachment_Offset.rotate(
            self.CA_L_Axis.normalize(),
            lower_control_arm_angle), Upright_Vector, PR_Vector, self.Rocker_S_Direction.rotate(
            self.Rocker_Rotation.normalize(), rocker_angle), self.Rocker_PR_Direction.rotate(
            self.Rocker_Rotation.normalize(), rocker_angle), S_Vector
    # def calculate_forces(self, normal, lateral, longitudinal):
