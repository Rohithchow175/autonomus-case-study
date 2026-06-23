import rclpy
from rclpy.node import Node

from sensor_msgs.msg import LaserScan
from geometry_msgs.msg import Twist


class AutonomousCleaner(Node):

    def __init__(self):
        super().__init__('autonomous_cleaner')

        self.cmd_pub = self.create_publisher(
            Twist,
            '/cmd_vel',
            10
        )

        self.scan_sub = self.create_subscription(
            LaserScan,
            '/scan',
            self.scan_callback,
            10
        )

    def scan_callback(self, msg):

        cmd = Twist()

        try:

            front = min(
                min(msg.ranges[0:90]),
                min(msg.ranges[-90:])
            )

            left = min(msg.ranges[30:150])

            right = min(msg.ranges[210:330])

        except:
            return

        # Obstacle very close
        if front < 0.6:

            cmd.linear.x = 0.0

            if left > right:
                cmd.angular.z = 1.5
            else:
                cmd.angular.z = -1.5

        # Obstacle ahead
        elif front < 1.0:

            cmd.linear.x = 0.10

            if left > right:
                cmd.angular.z = 0.8
            else:
                cmd.angular.z = -0.8

        # Clear path
        else:

            cmd.linear.x = 0.35
            cmd.angular.z = 0.0

        self.cmd_pub.publish(cmd)


def main(args=None):

    rclpy.init(args=args)

    node = AutonomousCleaner()

    try:
        rclpy.spin(node)

    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
