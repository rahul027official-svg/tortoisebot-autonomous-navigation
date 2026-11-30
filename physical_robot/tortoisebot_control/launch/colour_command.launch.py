from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
import os


def generate_launch_description():
    config = os.path.join(
        get_package_share_directory('tortoisebot_control'),
        'config',
        'robot_params.yaml'
    )
    return LaunchDescription([
        Node(
            package='tortoisebot_control',
            executable='colour_command_bot',
            name='colour_command_bot',
            output='screen',
            parameters=[config],
        )
    ])
