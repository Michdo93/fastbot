#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist


class VelocityLimiter(Node):
    def __init__(self):
        super().__init__('velocity_limiter')

        # Declare parameters
        self.declare_parameter('max_linear', 0.35)   # m/s
        self.declare_parameter('max_angular', 2.0)  # rad/s
        self.declare_parameter('min_linear', 0.1)   # m/s
        self.declare_parameter('min_angular', 0.5)  # rad/s

        self.max_linear = self.get_parameter('max_linear').value
        self.max_angular = self.get_parameter('max_angular').value
        self.min_linear = self.get_parameter('min_linear').value
        self.min_angular = self.get_parameter('min_angular').value

        # Create subscriber and publisher
        self.sub = self.create_subscription(Twist, '/cmd_vel', self.cmd_callback, 10)
        self.pub = self.create_publisher(Twist, '/cmd_vel_safe', 10)

        self.get_logger().info(
            f'Velocity limiter active: '
            f'max_linear={self.max_linear}, max_angular={self.max_angular}, '
            f'min_linear={self.min_linear}, min_angular={self.min_angular}'
        )

    def cmd_callback(self, msg: Twist):
        limited_vel = Twist()

        # Linear velocity limiting (with min and max)
        if msg.linear.x != 0.0:
            sign = 1.0 if msg.linear.x > 0 else -1.0
            abs_lin = abs(msg.linear.x)
            abs_lin = max(abs_lin, self.min_linear)
            abs_lin = min(abs_lin, self.max_linear)
            limited_vel.linear.x = sign * abs_lin
        else:
            limited_vel.linear.x = 0.0

        # Angular velocity limiting (with min and max)
        if msg.angular.z != 0.0:
            sign = 1.0 if msg.angular.z > 0 else -1.0
            abs_ang = abs(msg.angular.z)
            abs_ang = max(abs_ang, self.min_angular)
            abs_ang = min(abs_ang, self.max_angular)
            limited_vel.angular.z = sign * abs_ang
        else:
            limited_vel.angular.z = 0.0

        # Zero out unused components
        limited_vel.linear.y = 0.0
        limited_vel.linear.z = 0.0
        limited_vel.angular.x = 0.0
        limited_vel.angular.y = 0.0

        # Publish the safe command
        self.pub.publish(limited_vel)

    def destroy_node(self):
        self.get_logger().info('Velocity limiter shutting down.')
        super().destroy_node()


def main(args=None):
    rclpy.init(args=args)
    node = VelocityLimiter()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
