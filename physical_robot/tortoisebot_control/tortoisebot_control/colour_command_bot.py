#!/usr/bin/env python3
"""Terminal command interface with timed motion and front-LiDAR safety.

This is a reconstructed scaffold. Calibrate all timed motion parameters before
using on the physical robot. It deliberately does not claim precise navigation.
"""
import math
import threading
import time

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan


class ColourCommandBot(Node):
    def __init__(self):
        super().__init__('colour_command_bot')

        self.declare_parameter('scan_topic', '/scan')
        self.declare_parameter('cmd_vel_topic', '/cmd_vel')
        self.declare_parameter('scan_timeout', 1.0)
        self.declare_parameter('front_stop_distance', 0.35)
        self.declare_parameter('linear_speed', 0.08)
        self.declare_parameter('angular_speed', 0.35)
        self.declare_parameter('home_to_green_seconds', 2.0)
        self.declare_parameter('one_tile_seconds', 1.0)
        self.declare_parameter('turn_90_seconds', 1.0)
        self.declare_parameter('turn_180_seconds', 2.0)

        self.scan_topic = self.get_parameter('scan_topic').value
        self.cmd_vel_topic = self.get_parameter('cmd_vel_topic').value
        self.scan_timeout = float(self.get_parameter('scan_timeout').value)
        self.front_stop_distance = float(self.get_parameter('front_stop_distance').value)
        self.linear_speed = float(self.get_parameter('linear_speed').value)
        self.angular_speed = float(self.get_parameter('angular_speed').value)
        self.home_to_green_seconds = float(self.get_parameter('home_to_green_seconds').value)
        self.one_tile_seconds = float(self.get_parameter('one_tile_seconds').value)
        self.turn_90_seconds = float(self.get_parameter('turn_90_seconds').value)
        self.turn_180_seconds = float(self.get_parameter('turn_180_seconds').value)

        self.publisher = self.create_publisher(Twist, self.cmd_vel_topic, 10)
        self.subscription = self.create_subscription(
            LaserScan, self.scan_topic, self.scan_callback, 10
        )

        self.last_scan_time = 0.0
        self.front_distance = float('inf')
        self.scan_valid = False
        self.motion_lock = threading.Lock()
        self.motion = None
        self.motion_started = 0.0
        self.motion_duration = 0.0
        self.motion_description = 'idle'
        self.last_command_time = time.monotonic()
        self.running = True

        self.timer = self.create_timer(0.05, self.control_loop)
        self.get_logger().info(
            'TortoiseBot command node ready. Waiting for a valid LaserScan on %s.' %
            self.scan_topic
        )

    def scan_callback(self, msg):
        # Use a narrow front sector around 0 radians; ignore invalid/inf readings.
        values = []
        n = len(msg.ranges)
        if n == 0:
            return
        for i, distance in enumerate(msg.ranges):
            angle = msg.angle_min + i * msg.angle_increment
            if abs(angle) <= math.radians(15):
                if math.isfinite(distance) and msg.range_min <= distance <= msg.range_max:
                    values.append(distance)
        self.front_distance = min(values) if values else float('inf')
        self.scan_valid = True
        self.last_scan_time = time.monotonic()

    def publish_stop(self):
        self.publisher.publish(Twist())

    def scan_is_fresh(self):
        return self.scan_valid and (time.monotonic() - self.last_scan_time) <= self.scan_timeout

    def start_motion(self, linear, angular, duration, description):
        if duration <= 0:
            self.get_logger().warning('Motion duration must be positive.')
            return
        if not self.scan_is_fresh():
            self.get_logger().error('No fresh /scan data. Movement cancelled.')
            self.publish_stop()
            return
        with self.motion_lock:
            self.motion = (float(linear), float(angular))
            self.motion_started = time.monotonic()
            self.motion_duration = float(duration)
            self.motion_description = description
        self.get_logger().info('Starting timed motion: %s (%.2f s)' % (description, duration))

    def cancel_motion(self, reason='stopped'):
        with self.motion_lock:
            self.motion = None
            self.motion_description = 'idle'
        self.publish_stop()
        self.get_logger().info('Motion stopped: %s' % reason)

    def control_loop(self):
        now = time.monotonic()
        if not self.scan_is_fresh():
            if self.motion is not None:
                self.cancel_motion('LiDAR scan stale')
            return

        with self.motion_lock:
            motion = self.motion
            started = self.motion_started
            duration = self.motion_duration

        if motion is None:
            self.publish_stop()
            return

        if now - started >= duration:
            self.cancel_motion('timed movement complete')
            return

        linear, angular = motion
        # Front obstacle protection: block forward velocity, allow turning in place.
        if linear > 0.0 and self.front_distance < self.front_stop_distance:
            self.cancel_motion(
                'front obstacle at %.2f m' % self.front_distance
            )
            return

        cmd = Twist()
        cmd.linear.x = linear
        cmd.angular.z = angular
        self.publisher.publish(cmd)

    def execute_command(self, raw):
        command = ' '.join(raw.strip().lower().split())
        if not command:
            return True

        if command in ('help', '?'):
            print(
                '\nCommands:\n'
                '  go to green  - timed forward leg from home (calibrate first)\n'
                '  go to red    - one-tile forward leg (only if physically aligned)\n'
                '  go to blue   - one-tile forward leg (only if physically aligned)\n'
                '  go to yellow - one-tile forward leg (only if physically aligned)\n'
                '  back home    - configured timed reverse leg (calibrate first)\n'
                '  position     - report LiDAR/front safety status\n'
                '  stop         - stop immediately\n'
                '  quit         - stop and exit\n'
                '  help         - show commands\n'
                '\nNOTE: These are open-loop timed legs, not map-based Nav2 goals.\n'
            )
            return True

        if command == 'stop':
            self.cancel_motion('user stop')
            return True

        if command == 'quit':
            self.cancel_motion('user quit')
            self.running = False
            return False

        if command == 'position':
            age = time.monotonic() - self.last_scan_time if self.scan_valid else float('inf')
            print('LiDAR fresh: %s | front distance: %s | scan age: %.2f s' % (
                self.scan_is_fresh(),
                ('%.2f m' % self.front_distance) if math.isfinite(self.front_distance) else 'no return',
                age
            ))
            return True

        if command == 'go to green':
            self.start_motion(self.linear_speed, 0.0, self.home_to_green_seconds,
                              'home to green (timed)')
            return True

        if command in ('go to red', 'go to blue', 'go to yellow'):
            colour = command.split()[-1]
            self.start_motion(self.linear_speed, 0.0, self.one_tile_seconds,
                              'one-tile leg toward %s (timed)' % colour)
            return True

        if command == 'back home':
            self.start_motion(-self.linear_speed, 0.0, self.home_to_green_seconds,
                              'reverse timed leg toward home')
            return True

        print('Unknown command. Type "help".')
        return True


def main(args=None):
    rclpy.init(args=args)
    node = ColourCommandBot()

    spin_thread = threading.Thread(target=rclpy.spin, args=(node,), daemon=True)
    spin_thread.start()

    print('TortoiseBot colour command interface. Type "help".')
    try:
        while node.running and rclpy.ok():
            try:
                line = input('tortoisebot> ')
            except EOFError:
                break
            if not node.execute_command(line):
                break
    except KeyboardInterrupt:
        pass
    finally:
        node.cancel_motion('shutdown')
        node.running = False
        rclpy.shutdown()
        spin_thread.join(timeout=2.0)


if __name__ == '__main__':
    main()
