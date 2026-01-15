#!/usr/bin/env python3
"""Main robot control node."""

import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from geometry_msgs.msg import Twist


class RobotNode(Node):
    """Main robot control node."""

    def __init__(self):
        super().__init__('robot_node')

        self.declare_parameter('robot_name', 'my_robot')
        self.robot_name = self.get_parameter('robot_name').value

        self.cmd_vel_pub = self.create_publisher(Twist, 'cmd_vel', 10)
        self.status_pub = self.create_publisher(String, 'robot_status', 10)

        self.cmd_vel_sub = self.create_subscription(
            Twist, 'cmd_vel_input', self.cmd_vel_callback, 10
        )

        self.timer = self.create_timer(1.0, self.timer_callback)

        self.get_logger().info(f'Robot node started: {self.robot_name}')

    def cmd_vel_callback(self, msg: Twist):
        """Handle incoming velocity commands."""
        self.cmd_vel_pub.publish(msg)

    def timer_callback(self):
        """Publish robot status periodically."""
        msg = String()
        msg.data = f'{self.robot_name}: OK'
        self.status_pub.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = RobotNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
