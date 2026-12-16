#!/usr/bin/env python3
import rclpy
from rclpy.node import Node


class MyNode(Node): #create a class that inherits from Node
    def __init__(self): #constructor
        super().__init__("py_test") #call the parent constructor with the node name
        self.counter_ = 0 #initialize a counter variable
        self.get_logger().info("Hello World") #log a message
        self.create_timer(1.0, self.timer_callback) #create a timer that calls the callback function every 1 second

    def timer_callback(self): #callback function for the timer
            self.get_logger().info("Hello" + str(self.counter_)) #log a message
            self.counter_ += 1

def main(args=None): #main function
    rclpy.init(args=args) #initialize ROS2 communication
    node = MyNode() #create a node object
    rclpy.spin(node) #keep the node alive until interrupted
    rclpy.shutdown()

if __name__ == "__main__":
    main() #run/call the main function