#! /usr/bin/env/ python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32, String    

class SaftyController(Node):

    def __init__(self):
        super().__init__("safety_controller")
        self.sub = self.create_subscription(Float32, "/bus/distance", self.callback, 10)
        self.pub = self.create_publisher(String, "/bus/command", 10)
  
    def callback(self, msg: Float32):
        cmd = String()
        
        if msg.data < 5:
            cmd.data = "Stop"
        else:
            cmd.data = "Drive!"

        self.pub.publish(cmd)
      




def main(args=None):
    rclpy.init(args=args)
    node = SaftyController()
    rclpy.spin(node)

    rclpy.shutdown()



