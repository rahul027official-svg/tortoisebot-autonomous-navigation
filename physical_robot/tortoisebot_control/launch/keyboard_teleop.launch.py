from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package='tortoisebot_control',
            executable='keyboard_teleop',
            name='tortoisebot_keyboard_teleop',
            output='screen',
        )
    ])
