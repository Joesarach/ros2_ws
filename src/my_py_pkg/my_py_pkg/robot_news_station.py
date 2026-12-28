#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from example_interfaces.msg import String #import the String message type from example_interfaces package 
#make sure to add example_interfaces as a dependency in package.xml and CMakeLists.txt


class RobotNewsStation(Node): 
    def __init__(self):
        super().__init__("robot_news_station") 
        self.declare_parameter("robot_name", "C3P0")
        self.robot_name_ = self.get_parameter("robot_name").value
        self.publisher_ = self.create_publisher(String, "robot_news", 10) #create a publisher for the "robot_news" topic with String message type and queue size of 10
        self.timer = self.create_timer(0.5, self.publish_news) #create a timer that calls the publish_news method every 0.5 seconds
        self.get_logger().info("Robot News Station is up and running!") #log a message to indicate that the node is running

    def publish_news(self):
        msg = String() #create a new String message
        msg.data = f"Hi, this is {self.robot_name_} from the robot news station!" #set the data field of the message to the news string
        self.publisher_.publish(msg) #publish the message to the "robot_news" topic
 

def main(args=None):
    rclpy.init(args=args)
    node = RobotNewsStation() 
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == "__main__":
    main()
