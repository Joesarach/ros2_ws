Commonly used commands:
"CTRL" + "/" = quick way to comment
cd ../..
"--symlink-instal" : you don't need to build again after modifying the code

-----------------------------------
OOP Python Code Template for Nodes
#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
 
 
class MyCustomNode(Node): # MODIFY NAME
    def __init__(self):
        super().__init__("node_name") # MODIFY NAME
 
 
def main(args=None):
    rclpy.init(args=args)
    node = MyCustomNode() # MODIFY NAME
    rclpy.spin(node)
    rclpy.shutdown()
 
 
if __name__ == "__main__":
    main()


OOP C++ Code Template for Nodes
#include "rclcpp/rclcpp.hpp"
 
class MyCustomNode : public rclcpp::Node // MODIFY NAME
{
public:
    MyCustomNode() : Node("node_name") // MODIFY NAME
    {
    }
 
private:
};
 
int main(int argc, char **argv)
{
    rclcpp::init(argc, argv);
    auto node = std::make_shared<MyCustomNode>(); // MODIFY NAME
    rclcpp::spin(node);
    rclcpp::shutdown();
    return 0;
}
-----------------------------------

- Running and *renaming* a NODE:
" ros2 run my_py_pkg py_node --ros-args -r __node:=abc "
- Remapping and renaming publisher:
" ros2 run my_py_pkg robot_news_station  --ros-args -r __node:=my_station -r robot_news:=abc "
- Remapping and renaming subscriber:
" ros2 run my_py_pkg smartphone --ros-args -r robot_news:=abc "

- Remap the topic as well:
" ros2 run my_py_pkg robot_news_station  --ros-args -r __node:=my_station -r robot_news:=station4 -r robot_news:=my_news "
- Subscribing to a remapped topic:
" ros2 run my_py_pkg smartphone --ros-args -r robot_news:=asmartphone3 -r robot_news:=my_news "
---------------
- Run Turtlesim:
" ros2 run turtlesim turtle_teleop_key " 
- Publishing in turtlesim:
" ros2 topic pub -r 2 /turtle1/cmd_vel geometry_msgs/msg/Twist "{linear: {x: 1.0}, angular:{z: 1.0}}" "

---------------
COLCON BUILD:
make sure youre in ros2 workspace -> cd ros2_ws
- "colcon build" -> builds all packages inside the folder
- "colcon build --packages-select my_py_pkg" -> builds select package
- "colcon build --packages-select my_py_pkg --symlink-install" #gives the ability to run it without installing again, after making changes---------------
Activity:
- go to the folder containing the nodes: " cd ros2_ws/src/my_py_pkg/my_py_pkg/ " -> ls to see the nodes
- add a new node: " touch number_publisher.py "
- make it executable: " chmod +x number_publisher.py "
- -> open VsCode and go into the newly created node file -> paste the template -> modify names
- add the interface in the node: " from example_interfaces.msg import Int64 " (make sure the package.xml has the dependency "example_interfaces" installed)
- Create a publisher in the constructor: " self.number_publisher_ = self.create_publisher(Int64, "number", 10) "
- Create a function to publish a message on that topic: "
        msg = Int64()
        msg.data = self.number_ 
        self.number_publisher_.publish(msg)
        "
- Call frequency(every 1.0 sec): " 
        self.number_timer_ = self.create_timer(1.0, self.publish_number)
        self.get_logger().info("Number publisher has been started.")
    "
- Create an exacutable on setup.py: "number_publisher = my_py_pkg.number_publisher:main",
- Build the package in ros2_ws: "colcon build --packages-select my_py_pkg --symlink-install"
---------------
- "rqt" or "rqt_graph"
source terminal , then run node(s)


---------------
Activity:
- go to the folder containing the nodes: " cd ros2_ws/src/my_py_pkg/my_py_pkg/ " -> ls to see the nodes
- add a new node: " touch number_publisher.py "
- make it executable: " chmod +x number_publisher.py "
- -> open VsCode and go into the newly created node file -> paste the template -> modify names
- add the interface in the node: " from example_interfaces.msg import Int64 " (make sure the package.xml has the dependency "example_interfaces" installed)
- Create a publisher in the constructor: " self.number_publisher_ = self.create_publisher(Int64, "number", 10) "
- Create a function to publish a message on that topic: "
        msg = Int64()
        msg.data = self.number_ 
        self.number_publisher_.publish(msg)
        "
- Call frequency(every 1.0 sec): " 
        self.number_timer_ = self.create_timer(1.0, self.publish_number)
        self.get_logger().info("Number publisher has been started.")
    "
- Create an exacutable on setup.py: "number_publisher = my_py_pkg.number_publisher:main",
- Build the package in ros2_ws: "colcon build --packages-select my_py_pkg --symlink-install"
- Go back and "source .bashrc" all terminals or close and open new ones
---------------
---------------
Service Server (AddTwoInts):
- (optional) check the service interface fields in terminal: " ros2 interface show example_interfaces/srv/AddTwoInts "
- go to the folder containing the nodes: " cd ros2_ws/src/my_py_pkg/my_py_pkg/ " -> ls to see the nodes
- add a new node: " touch add_two_ints_server.py "
- make it executable: " chmod +x add_two_ints_server.py "
- -> open VsCode (" code . " from ros2_ws/src) and go into the newly created node file -> paste the template -> modify names (AddTwoIntsServerNode, "add_two_ints_server")
- add the service interface at the top of the node: " from example_interfaces.srv import AddTwoInts " (make sure package.xml has the dependency "example_interfaces")
- Create a service server in the constructor (__init__): "
        self.server_ = self.create_service(
            AddTwoInts, "add_two_ints", self.callback_add_two_ints)
        self.get_logger().info("Add Two Ints server has been started.")
    "
- Create the callback function inside the class (indented 4 spaces, aligned with def __init__): "
    def callback_add_two_ints(self, request: AddTwoInts.Request, response: AddTwoInts.Response):
        response.sum = request.a + request.b
        self.get_logger().info(str(request.a) + " + " +
                               str(request.b) + " = " + str(response.sum))
        return response
    "
- Create an executable in setup.py (inside console_scripts): "add_two_ints_server = my_py_pkg.add_two_ints_server:main",
- Build the package in ros2_ws: " colcon build --packages-select my_py_pkg --symlink-install "
- Go back and " source ~/.bashrc " all terminals or close and open new ones
- Run the server in terminal 1: " ros2 run my_py_pkg add_two_ints_server "
- Test the service in terminal 2: " ros2 service call /add_two_ints example_interfaces/srv/AddTwoInts "{a: 3, b: 7}" "
----------------
#Good practice using turtlesim (no opening the code and finding everything form the terminal)
- list/show all the commands:
"ros2 service list"
- find the interface/path for the selected command:
"ros2 service type /(command)"
- get the instructions/what you need to provide:
"ros2 interface show (command interface)"
- r
"ros2 service call /(command) (interface) "{(provide requirements)}"
----------------