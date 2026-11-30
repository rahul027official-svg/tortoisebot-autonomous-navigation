#!/usr/bin/env python3
"""Simple WASD teleoperation for ROS 2 Galactic; publishes zero on exit."""
import sys
import select
import termios
import tty

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist


HELP = """
WASD teleoperation
  w: forward       s: reverse
  a: rotate left   d: rotate right
  space: stop      q: quit

Hold a key briefly; this terminal teleop uses non-blocking key reads.
"""


class KeyboardTeleop(Node):
    def __init__(self):
        super().__init__('tortoisebot_keyboard_teleop')
        self.declare_parameter('cmd_vel_topic', '/cmd_vel')
        self.declare_parameter('linear_speed', 0.08)
        self.declare_parameter('angular_speed', 0.35)
        self.publisher = self.create_publisher(
            Twist, self.get_parameter('cmd_vel_topic').value, 10
        )
        self.linear_speed = float(self.get_parameter('linear_speed').value)
        self.angular_speed = float(self.get_parameter('angular_speed').value)

    def send(self, linear=0.0, angular=0.0):
        msg = Twist()
        msg.linear.x = linear
        msg.angular.z = angular
        self.publisher.publish(msg)


def main(args=None):
    if not sys.stdin.isatty():
        raise RuntimeError('Run keyboard_teleop in an interactive terminal.')
    settings = termios.tcgetattr(sys.stdin)
    rclpy.init(args=args)
    node = KeyboardTeleop()
    print(HELP)
    try:
        tty.setraw(sys.stdin.fileno())
        while rclpy.ok():
            ready, _, _ = select.select([sys.stdin], [], [], 0.1)
            if not ready:
                node.send(0.0, 0.0)
                continue
            key = sys.stdin.read(1).lower()
            if key == 'w':
                node.send(node.linear_speed, 0.0)
            elif key == 's':
                node.send(-node.linear_speed, 0.0)
            elif key == 'a':
                node.send(0.0, node.angular_speed)
            elif key == 'd':
                node.send(0.0, -node.angular_speed)
            elif key == ' ':
                node.send(0.0, 0.0)
            elif key == 'q':
                break
            else:
                node.send(0.0, 0.0)
    except KeyboardInterrupt:
        pass
    finally:
        node.send(0.0, 0.0)
        termios.tcsetattr(sys.stdin, termios.TCSADRAIN, settings)
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
