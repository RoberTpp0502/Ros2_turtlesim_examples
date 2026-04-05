#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from turtlesim.msg import Pose
from geometry_msgs.msg import Twist

class pub_sub(Node):
    def __init__(self):
        super().__init__('pub_sub')
        self.get_logger().info("merge merge")
        self.cmd_viteza=self.create_publisher(Twist,"/turtle1/cmd_vel",10)
        self.poz_situatia=self.create_subscription(Pose,"/turtle1/pose",self.callback,10)
    
    def callback(self,pose:Pose):
        cmd=Twist()
        if pose.x>9 or pose.x<2 or pose.y>9 or pose.y<2:
            cmd.angular.z =0.9
            cmd.linear.x = 1.0
        else:
            cmd.angular.z =0.0
            cmd.linear.x = 5.0
        self.cmd_viteza.publish(cmd)
        


def main(args=None):
    rclpy.init(args=args)
    node=pub_sub()
    rclpy.spin(node)
    rclpy.shutdown()


