"""Launch file for robot system."""

from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration


def generate_launch_description():
    robot_name_arg = DeclareLaunchArgument(
        'robot_name',
        default_value='my_robot',
        description='Name of the robot'
    )

    robot_node = Node(
        package='robot_main',
        executable='robot_node.py',
        name='robot_node',
        parameters=[{
            'robot_name': LaunchConfiguration('robot_name')
        }],
        output='screen'
    )

    sensor_node = Node(
        package='robot_main',
        executable='sensor_node.py',
        name='sensor_node',
        parameters=[{
            'publish_rate': 10.0,
            'num_sensors': 5
        }],
        output='screen'
    )

    return LaunchDescription([
        robot_name_arg,
        robot_node,
        sensor_node,
    ])
