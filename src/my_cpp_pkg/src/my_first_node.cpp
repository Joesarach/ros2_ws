#include "rclcpp/rclcpp.hpp"

class MyNode : public rclcpp::Node
{
public:
    MyNode() : Node("cpp_test"), counter_(0) // Constructor initializes the node with the name "cpp_test"
    {
        RCLCPP_INFO(this->get_logger(), "Hello world"); // Log "Hello world" message
        timer_ = this->create_wall_timer(
            std::chrono::seconds(1), // Set the timer to trigger every 1 second
            std::bind(&MyNode::timer_callback, this) // Bind the timer callback function
        );
    }
private:
    void timer_callback() // Callback function for the timer
    {
        RCLCPP_INFO(this->get_logger(), "Timer callback triggered %d", counter_); // Log message when timer triggers
        counter_++;
    }
    rclcpp::TimerBase::SharedPtr timer_; // Timer to periodically call a callback function
    int counter_ = 0; // Counter to keep track of the number of times the timer callback has been called
};

int main(int argc, char **argv) 
{
    rclcpp::init(argc, argv); // Initialize the ROS 2 client library
    auto node = std::make_shared<MyNode>(); // Create an instance of MyNode
    rclcpp::spin(node); // Keep the node alive and processing callbacks
    rclcpp::shutdown();
    return 0;
}