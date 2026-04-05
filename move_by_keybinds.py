import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import sys, select, termios, tty

class JustArrows(Node):
    def __init__(self):
        super().__init__('just_arrows_node')
        self.pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.settings = termios.tcgetattr(sys.stdin)
        

    def get_key(self):
        tty.setraw(sys.stdin.fileno())
        rlist, _, _ = select.select([sys.stdin], [], [], 0.1)
        if rlist:
            key = sys.stdin.read(1)
            if key == '\x1b': 
                key += sys.stdin.read(2)
        else:
            key = ''
        termios.tcsetattr(sys.stdin, termios.TCSADRAIN, self.settings)
        return key

    def run(self):
        try:
            while rclpy.ok():
                key = self.get_key()
                msg = Twist()

                if key == '\x1b[A':  
                    msg.linear.x = 2.0
                elif key == '\x1b[B': 
                    msg.linear.x = -2.0
                elif key == '\x1b[D':
                    msg.angular.z = 2.0
                elif key == '\x1b[C': 
                    msg.angular.z = -2.0
                elif key == '\x03':   
                    break
                else:
                    
                    msg.linear.x = 0.0
                    msg.angular.z = 0.0

                self.pub.publish(msg)
        finally:
            
            self.pub.publish(Twist())
            termios.tcsetattr(sys.stdin, termios.TCSADRAIN, self.settings)

def main():
    rclpy.init()
    node = JustArrows()
    node.run()
    rclpy.shutdown()

if __name__ == '__main__':
    main()