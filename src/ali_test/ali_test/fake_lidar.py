#! /usr/bin/env/ python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32, String    

class FakeLidar(Node):

    def __init__(self):
        super().__init__("fake_lidar")
        self.timer = self.create_timer(0.5, self.callback)
        self.fake_distance = self.create_publisher(Float32, "/bus/distance",10)

    def callback(self):
        msg = Float32()
        msg.data = 5.0
        self.fake_distance.publish(msg)
            





def main(args=None):
    rclpy.init(args=args)
    node = FakeLidar()
    rclpy.spin(node)

    rclpy.shutdown()



