import rclpy
from rclpy.node import Node

class AwabNode(Node):
    
    def __init__(self):

        super().__init__("awab_node")
        self.create_timer(1.0, self.timer_callback)

    def timer_callback(self):
        self.get_logger().info("Awab node is running")


def main(args=None):
    
    rclpy.init(args=args)

    awab_node = AwabNode()
    rclpy.spin(awab_node)

    rclpy.shutdown()