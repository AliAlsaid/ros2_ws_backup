# usr/bin/ env python3
import rclpy
from rclpy.node import Node

class node1(Node):

    def __init__(self):
        super().__init__("my_first_node")
        self.counter = 0
        self.create_timer(1.0, self.time_callback)


    def time_callback(self):
        self.get_logger().info("Hello ROS2 " + str(self.counter))
        self.counter += 1

        
def main(args=None):
    rclpy.init(args=args)
    node = node1()
    rclpy.spin(node)


 
    rclpy.shutdown()






if __name__ == "__main__":
    main()