import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from geometry_msgs.msg import Twist
from cv_bridge import CvBridge
import cv2
import numpy as np

class TurtleFollower(Node):
    def __init__(self):
        super().__init__('turtle_follower')
        self.subscription = self.create_subscription(Image, '/image_raw', self.listener_callback, 10)
        self.bridge = CvBridge()

    def listener_callback(self, msg):
        self.get_logger().info("recieving image")
        bridge = CvBridge()

        try:
            current_frame = bridge.imgmsg_to_cv2(msg)
            cv2.imshow('ros camera' , current_frame)        
            cv2.waitKey(1)
        except Exception as e:
            self.get_logger().error(f"Error converting image: {e}")

def main(args=None):
    rclpy.init(args=args)
    node = TurtleFollower()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
    cv2.destroyAllWindows()
