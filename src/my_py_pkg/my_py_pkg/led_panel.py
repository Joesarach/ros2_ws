#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from my_robot_interfaces.msg import LedStateArray
from my_robot_interfaces.srv import SetLed


class LedPanelNode(Node):
    def __init__(self):
        super().__init__("led_panel")
        self.declare_parameter("led_states", [0, 0, 0])
        self.led_states_ = self.get_parameter("led_states").value
        self.state_array_pub_ = self.create_publisher(LedStateArray, "led_panel_state", 10)
        self.timer_ = self.create_timer(5.0, self.publish_led_states)
        self.set_led_service_ = self.create_service(SetLed, "set_led", self.callback_set_led)
        self.get_logger().info("LED Panel Node has been started.")
        

    def publish_led_states(self):
        msg = LedStateArray()
        msg.led_states = self.led_states_
        self.state_array_pub_.publish(msg)

    def callback_set_led(self, request: SetLed.Request, response: SetLed.Response):
        if request.led_number > len(self.led_states_) or request.led_number <= 0:
            response.success = False
            response.message = "Invalid LED number."
            return response
        else:
            if request.state not in [0, 1]:
                response.success = False
                response.message = "Invalid LED state. Please use 0 or 1."
                return response
            self.led_states_[request.led_number - 1] = request.state
            self.publish_led_states()
            response.success = True
            response.message = f"LED {request.led_number} state set to {request.state}."
            return response

def main(args=None):
    rclpy.init(args=args)
    node = LedPanelNode()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == "__main__":
    main()
