#!/usr/bin/env python3
"""Sensor simulation node."""

import random
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32MultiArray


class SensorNode(Node):
    """Simulated sensor node."""

    def __init__(self):
        super().__init__('sensor_node')

        self.declare_parameter('publish_rate', 10.0)
        self.declare_parameter('num_sensors', 5)

        rate = self.get_parameter('publish_rate').value
        self.num_sensors = self.get_parameter('num_sensors').value

        self.sensor_pub = self.create_publisher(
            Float32MultiArray, 'sensor_data', 10
        )

        self.timer = self.create_timer(1.0 / rate, self.timer_callback)

        self.get_logger().info(
            f'Sensor node started with {self.num_sensors} sensors'
        )

    def timer_callback(self):
        """Publish simulated sensor data."""
        msg = Float32MultiArray()
        msg.data = [random.uniform(0.1, 10.0) for _ in range(self.num_sensors)]
        self.sensor_pub.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = SensorNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
