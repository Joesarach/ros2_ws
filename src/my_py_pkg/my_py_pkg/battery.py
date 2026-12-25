#!/usr/bin/env python3
from functools import partial
import rclpy
from rclpy.node import Node
from my_robot_interfaces.srv import SetLed


class BatteryNode(Node):
    def __init__(self):
        super().__init__("battery")
        self.battery_state_ = "full"
        self.counter_ = 0
        self.set_led_client_ = self.create_client(SetLed, "set_led")
        self.battery_timer_ = self.create_timer(1.0, self.check_battery_state)
        self.get_logger().info("Battery node has been started.")

    def check_battery_state(self):
        self.counter_ += 1
        if self.battery_state_ == "full":
            if self.counter_ >= 4:
                self.battery_state_ = "empty"
                self.counter_ = 0
                self.get_logger().info("Battery is empty! Charging...")
                self.call_set_led(3, 1)
        else:
            if self.counter_ >= 6:
                self.battery_state_ = "full"
                self.counter_ = 0
                self.get_logger().info("Battery is now full.")
                self.call_set_led(3, 0)

    def call_set_led(self, led_number, state):
        while not self.set_led_client_.wait_for_service(1.0):
            self.get_logger().warn("Waiting for Set Led server...")

        request = SetLed.Request()
        request.led_number = led_number
        request.state = state

        future = self.set_led_client_.call_async(request)
        future.add_done_callback(
            partial(self.callback_call_set_led, led_number=led_number, state=state)
        )

    def callback_call_set_led(self, future, led_number, state):
        response: SetLed.Response = future.result()
        self.get_logger().info(
            f"LED {led_number} -> {state} | success={response.success} ({response.message})"
        )


def main(args=None):
    rclpy.init(args=args)
    node = BatteryNode()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == "__main__":
    main()