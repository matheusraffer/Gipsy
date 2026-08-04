class Robot:

    def update(self, hand):

        if hand.closed:

            self.close_gripper()

        else:

            self.open_gripper()