import rclpy
from rclpy.node import Node

class LidarSensor(Node):

    def __init__(self):

        super().__init__("lidar_sensor")
        self.create_timer(1.0, self.timer_callback)

    def timer_callback(self):
        self.get_logger().info(" object detected at 10.5 m")


def main(args=None):

    rclpy.init(args=args)

    lidar_sensor = LidarSensor()
    rclpy.spin(lidar_sensor)

    rclpy.shutdown()



if __name__ == "__main__":
    main()