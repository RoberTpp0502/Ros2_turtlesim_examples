#!/usr/bin?env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist


class cercul(Node):

    def __init__(self):
        super().__init__('fac_un_cerc')
        self.viteza = self.create_publisher(Twist,"/turtle1/cmd_vel",10)
        self.timer = self.create_timer(0.5, self.trimite_comanda_de_viteza)
        self.get_logger().info("s-a trimis comanda boss si incepe rularea hehe")
    
    def trimite_comanda_de_viteza(self):
        mesaju=Twist()
        mesaju.linear.x =2.0
        mesaju.angular.z=1.0
        self.viteza.publish(mesaju)
        

def main(args=None):
    rclpy.init(args=args)
    node=cercul()
    rclpy.spin(node)
    rclpy.shutdown()


