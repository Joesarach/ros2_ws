--------------------------------------------------------------------------------
Quick Shortcuts & Build Commands
--------------------------------------------------------------------------------

- **VS Code / Terminal:** `Ctrl + /` (comment/uncomment) · `Ctrl + S` (save) · `cd ../..` (go up 2 folders)
- **`--symlink-install`:** lets Python code edits take effect without rebuilding (still rebuild after adding new files, editing `setup.py`, or editing `.msg`/`.srv` files).
- **Visualize live graph:** run `rqt` or `rqt_graph` in a sourced terminal while nodes are running.
- **(Terminal) Build commands** (ALWAYS run from workspace root `~/ros2_ws`, NEVER inside `src/`):

```bash
cd ~/ros2_ws                                                    # 1. go to workspace root
colcon build                                                    # build all packages
colcon build --packages-select my_py_pkg                        # build only one package
colcon build --packages-select my_py_pkg --symlink-install      # build + live Python edits
source ~/.bashrc                                                # 2. reload current terminal
```

--------------------------------------------------------------------------------
Create a New ROS 2 Workspace & Python Package
--------------------------------------------------------------------------------

- **(Terminal) Full setup in order:**

```bash
mkdir -p ~/my_ws/src                                            # 1. create workspace + src/ (-p creates parent folders)
cd ~/my_ws/src                                                  # 2. move into src/
ros2 pkg create my_pkg_name --build-type ament_python --dependencies rclpy example_interfaces  # 3. create Python pkg

# 4. create .gitignore in workspace root (blocks build files & 900MB+ VS Code cache from GitHub)
printf "build/\ninstall/\nlog/\n.vscode/\n*.vc.db\n__pycache__/\n*.pyc\n" > ~/my_ws/.gitignore

cd ~/my_ws                                                      # 5. go back to workspace root
colcon build --symlink-install                                  # 6. initial build

# 7. auto-source in every new terminal (use local_setup.bash for extra workspaces alongside ros2_ws)
echo "source ~/my_ws/install/local_setup.bash" >> ~/.bashrc     # append source line to ~/.bashrc
source ~/.bashrc                                                # 8. apply ~/.bashrc in current terminal
```

- **(Terminal) Remove a typo'd workspace line from `~/.bashrc`:**

```bash
sed -i '/wrong_ws_name/d' ~/.bashrc                             # 1. delete any line matching wrong_ws_name
source ~/.bashrc                                                # 2. reload terminal
```

--------------------------------------------------------------------------------
OOP Node Templates
--------------------------------------------------------------------------------

- **Python (`template_python_node.py`):**

```python
#!/usr/bin/env python3
import rclpy
from rclpy.node import Node


class MyCustomNode(Node):  # MODIFY NAME
    def __init__(self):
        super().__init__("node_name")  # MODIFY NAME


def main(args=None):
    rclpy.init(args=args)
    node = MyCustomNode()  # MODIFY NAME
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == "__main__":
    main()
```

- **C++ (`template_cpp_node.cpp`):**

```cpp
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
```

--------------------------------------------------------------------------------
Remapping, Renaming & Turtlesim
--------------------------------------------------------------------------------

- **(Terminal) Rename nodes (`__node:=`) and remap topics (`old:=new`) at runtime:**

```bash
# Rename a node without changing code
ros2 run my_py_pkg py_node --ros-args -r __node:=abc

# Rename node + remap its topic (both pub and sub must use the same new topic name)
ros2 run my_py_pkg robot_news_station --ros-args -r __node:=my_station -r robot_news:=my_news
ros2 run my_py_pkg smartphone --ros-args -r __node:=smartphone3 -r robot_news:=my_news
```

- **(Terminal) Turtlesim quick test:**

```bash
ros2 run turtlesim turtlesim_node                               # start turtle window
ros2 run turtlesim turtle_teleop_key                            # drive turtle with arrow keys
# Publish velocity commands at 2 Hz directly from terminal:
ros2 topic pub -r 2 /turtle1/cmd_vel geometry_msgs/msg/Twist "{linear: {x: 1.0}, angular: {z: 1.0}}"
```

--------------------------------------------------------------------------------
Section 5 — Topics (Publisher, Subscriber & Relay)
--------------------------------------------------------------------------------

- **1. (Terminal) Create a new Python node & inspect the message** (same setup for every new node):

```bash
cd ~/ros2_ws/src/my_py_pkg/my_py_pkg                            # 1. go to inner folder containing Python nodes
ls                                                              # 2. list existing nodes
touch node_name.py                                              # 3. create empty Python file
chmod +x node_name.py                                           # 4. make file executable (+x)
ros2 interface show example_interfaces/msg/Int64                # 5. check message field names (or String, Float64, Bool)
cd ~/ros2_ws/src && code .                                      # 6. move to src/ and open VS Code here
```

- **2. (VS Code) Setup the file:**
  - Open `node_name.py`, paste the Python OOP template, rename class + node, confirm `example_interfaces` is in `package.xml`, and add the import at the top:

```python
from example_interfaces.msg import Int64
```

- **3A. (VS Code) Publisher (uses a timer):**
  - Inside `__init__` (8 spaces):

```python
        self.number_ = 2
        self.number_publisher_ = self.create_publisher(Int64, "number", 10)
        self.number_timer_ = self.create_timer(1.0, self.publish_number)
        self.get_logger().info("Number publisher has been started.")
```

  - Callback inside class (4 spaces, aligned with `def __init__`):

```python
    def publish_number(self):
        msg = Int64()
        msg.data = self.number_
        self.number_publisher_.publish(msg)
```

- **3B. (VS Code) Subscriber Only (listens & reacts — NO timer needed):**
  - Inside `__init__` (8 spaces):

```python
        self.subscriber_ = self.create_subscription(
            Int64, "topic_name", self.callback_topic_name, 10)
        self.get_logger().info("Node has been started.")
```

  - Callback inside class (4 spaces):

```python
    def callback_topic_name(self, msg: Int64):
        self.get_logger().info(str(msg.data))
```

- **3C. (VS Code) Subscriber + Publisher Relay (like `number_counter`):**
  - Inside `__init__` (8 spaces):

```python
        self.counter_ = 0
        self.publisher_ = self.create_publisher(Int64, "out_topic", 10)
        self.subscriber_ = self.create_subscription(
            Int64, "in_topic", self.callback_in_topic, 10)
```

  - Callback inside class (4 spaces):

```python
    def callback_in_topic(self, msg: Int64):
        self.counter_ += msg.data
        new_msg = Int64()
        new_msg.data = self.counter_
        self.publisher_.publish(new_msg)
```

- **4. (VS Code + Terminal) Register, build, source & run:**
  - **(VS Code)** Open `~/ros2_ws/src/my_py_pkg/setup.py`, add under `'console_scripts'`, and save (`Ctrl + S`):

```python
"node_name = my_py_pkg.node_name:main",
```

  - **(Terminal)** Build from workspace root, reload, and run:

```bash
cd ~/ros2_ws                                                    # 1. go to workspace root
colcon build --packages-select my_py_pkg --symlink-install      # 2. build package
source ~/.bashrc                                                # 3. reload terminal (or open new one)
ros2 run my_py_pkg node_name                                    # 4. run the node
```

- **5. (Terminal) Topic debug commands** (run in another terminal while nodes are active):

```bash
ros2 node list                                                  # list running nodes
ros2 topic list                                                 # list active topics
ros2 topic echo /topic_name                                     # print live messages on topic
ros2 topic info /topic_name                                     # show msg type + pub/sub count
ros2 topic hz /topic_name                                       # check publish rate (Hz)
rqt_graph                                                       # open visual node/topic map
ros2 topic pub -r 1 /topic_name example_interfaces/msg/Int64 "{data: 2}"  # publish fake msg at 1 Hz to test subs
```

--------------------------------------------------------------------------------
Section 6 — Services (Server & CLI Discovery)
--------------------------------------------------------------------------------

- **1. (Terminal) Check the service interface & create the server file:**

```bash
ros2 interface show example_interfaces/srv/AddTwoInts           # 1. check request (above ---) & response (below ---) fields
cd ~/ros2_ws/src/my_py_pkg/my_py_pkg                            # 2. go to inner folder containing Python nodes
ls                                                              # 3. list existing nodes
touch add_two_ints_server.py                                    # 4. create empty server file
chmod +x add_two_ints_server.py                                 # 5. make file executable (+x)
cd ~/ros2_ws/src && code .                                      # 6. open VS Code in src/ folder
```

- **2. (VS Code) Write the Service Server** (save with `Ctrl + S`):
  - Paste Python OOP template, confirm `example_interfaces` is in `package.xml`, and rename to `AddTwoIntsServerNode` / `"add_two_ints_server"`.
  - Top import:

```python
from example_interfaces.srv import AddTwoInts
```

  - Inside `__init__` (8 spaces — NO queue size `10`):

```python
        self.server_ = self.create_service(
            AddTwoInts, "add_two_ints", self.callback_add_two_ints)
        self.get_logger().info("Add Two Ints server has been started.")
```

  - Callback inside class (4 spaces — MUST end with `return response`):

```python
    def callback_add_two_ints(self, request: AddTwoInts.Request, response: AddTwoInts.Response):
        response.sum = request.a + request.b
        self.get_logger().info(str(request.a) + " + " +
                               str(request.b) + " = " + str(response.sum))
        return response
```

- **3. (VS Code + Terminal) Register, build, run & call:**
  - **(VS Code)** Open `~/ros2_ws/src/my_py_pkg/setup.py`, add under `'console_scripts'`, and save (`Ctrl + S`):

```python
"add_two_ints_server = my_py_pkg.add_two_ints_server:main",
```

  - **(Terminal 1)** Build, reload, and start server:

```bash
cd ~/ros2_ws                                                    # 1. go to workspace root
colcon build --packages-select my_py_pkg --symlink-install      # 2. build package
source ~/.bashrc                                                # 3. reload terminal
ros2 run my_py_pkg add_two_ints_server                          # 4. start service server
```

  - **(Terminal 2)** Call the running service:

```bash
ros2 service call /add_two_ints example_interfaces/srv/AddTwoInts "{a: 3, b: 7}"  # send request & print response
```

- **4. (Terminal) Discover & call ANY unknown service (e.g., Turtlesim, without opening code):**

```bash
ros2 service list                                               # 1. list all active services
ros2 service type /service_name                                 # 2. find the service's interface path
ros2 interface show <interface_path>                            # 3. view required request fields (above ---)
ros2 service call /service_name <interface_path> "{...}"        # 4. call service with those fields
```

--------------------------------------------------------------------------------
Section 7 — Custom Interfaces (.msg & .srv)
--------------------------------------------------------------------------------

- **1. (Terminal) Create & clean the interface package**
  - MUST use default `ament_cmake` (do NOT pass `--build-type ament_python`).

```bash
cd ~/ros2_ws/src                                                # 1. go to src/ folder
ros2 pkg create my_robot_interfaces                             # 2. create ament_cmake interface package
cd ~/ros2_ws/src/my_robot_interfaces                            # 3. move into the new package
ls                                                              # 4. view generated folders
rm -rf include/ src/                                            # 5. delete unused C++ folders (-r recursive, -f force)
mkdir msg srv                                                   # 6. create msg/ and srv/ folders
```

- **2. (Terminal) Create the `.msg` and `.srv` files**
  - Or right-click `msg/` or `srv/` in VS Code → **New File**.
  - Naming rules: filenames MUST be `PascalCase` with **no underscores** (`HardwareStatus.msg`); fields MUST be `snake_case` (`are_motors_ready`).

```bash
cd ~/ros2_ws/src/my_robot_interfaces                            # 1. make sure you're in package root
touch msg/HardwareStatus.msg                                    # 2. create empty .msg file
touch srv/ComputeRectangleArea.srv                              # 3. create empty .srv file
```

- **3. (VS Code) Fill in your `.msg` / `.srv` files** (save with `Ctrl + S`)
  - Common primitives: `bool`, `int64`, `float64`, `string`, `int64[]` (dynamic array).
  - Open `~/ros2_ws/src/my_robot_interfaces/msg/HardwareStatus.msg` (Topics — one-way):

```text
float64 temperature
bool are_motors_ready
string debug_message
```

  - Open `~/ros2_ws/src/my_robot_interfaces/srv/ComputeRectangleArea.srv` (Services — Request above `---`, Response below):

```text
float64 length
float64 width
---
float64 area
```

- **4. (VS Code) Edit `package.xml`** (save with `Ctrl + S`)
  - Open `~/ros2_ws/src/my_robot_interfaces/package.xml` and add these 3 lines right under `<buildtool_depend>ament_cmake</buildtool_depend>`:

```xml
  <buildtool_depend>rosidl_default_generators</buildtool_depend>
  <exec_depend>rosidl_default_runtime</exec_depend>
  <member_of_group>rosidl_interface_packages</member_of_group>
```

- **5. (VS Code) Edit `CMakeLists.txt`** (save with `Ctrl + S`)
  - Open `~/ros2_ws/src/my_robot_interfaces/CMakeLists.txt`. Keep the top lines (`cmake_minimum_required`, `project`, compiler flags), optionally delete `if(BUILD_TESTING)...endif()`, and list **every** `.msg` and `.srv` file:

```cmake
find_package(ament_cmake REQUIRED)
find_package(rosidl_default_generators REQUIRED)

rosidl_generate_interfaces(${PROJECT_NAME}
  "msg/HardwareStatus.msg"
  "srv/ComputeRectangleArea.srv"
)

ament_export_dependencies(rosidl_default_runtime)

ament_package()
```

  - *Using types from another package (e.g., `geometry_msgs`):* add `<depend>geometry_msgs</depend>` in `package.xml`, `find_package(geometry_msgs REQUIRED)` in `CMakeLists.txt`, and `DEPENDENCIES geometry_msgs` inside `rosidl_generate_interfaces(...)`.

- **6. (Terminal) Build, source & verify**
  - ALWAYS build from `~/ros2_ws` and **re-run after every `.msg` or `.srv` edit** (no `--symlink-install` shortcut for interfaces):

```bash
cd ~/ros2_ws                                                    # 1. go to workspace root
colcon build --packages-select my_robot_interfaces              # 2. compile interfaces into Python/C++ code
source ~/.bashrc                                                # 3. reload terminal so ROS 2 sees new interfaces

ros2 interface show my_robot_interfaces/msg/HardwareStatus      # 4. verify custom .msg fields
ros2 interface show my_robot_interfaces/srv/ComputeRectangleArea # 5. verify custom .srv fields
ros2 interface package my_robot_interfaces                      # 6. list all interfaces in this package
```

- **7. (VS Code + Terminal) Use your custom interface in a Python node (`my_py_pkg`)**
  - **(VS Code)** Open `~/ros2_ws/src/my_py_pkg/package.xml` and add:

```xml
  <depend>my_robot_interfaces</depend>
```

  - **(Terminal)** Create & make executable inside the inner package folder:

```bash
cd ~/ros2_ws/src/my_py_pkg/my_py_pkg                            # 1. go to inner Python nodes folder
touch hardware_status_publisher.py                              # 2. create empty node file
chmod +x hardware_status_publisher.py                           # 3. make file executable (+x)
```

  - **(VS Code)** Import and use inside `hardware_status_publisher.py`:

```python
from my_robot_interfaces.msg import HardwareStatus
from my_robot_interfaces.srv import ComputeRectangleArea

msg = HardwareStatus()
msg.temperature = 43.7
msg.are_motors_ready = True
msg.debug_message = "Nothing special"
self.hw_status_pub_.publish(msg)
```

  - **(VS Code)** Register in `~/ros2_ws/src/my_py_pkg/setup.py` under `'console_scripts'` and save (`Ctrl + S`):

```python
"hw_status_publisher = my_py_pkg.hardware_status_publisher:main",
```

  - **(Terminal)** Rebuild `my_py_pkg`, source, and run:

```bash
cd ~/ros2_ws                                                    # 1. go to workspace root
colcon build --packages-select my_py_pkg --symlink-install      # 2. build Python package
source ~/.bashrc                                                # 3. reload terminal
ros2 run my_py_pkg hw_status_publisher                          # 4. run the node
```










RAW DATA


Commonly used commands:
"CTRL" + "/" = quick way to comment
cd ../..
"--symlink-instal" : you don't need to build again after modifying the code

---------------
Create a New ROS 2 Workspace & Python Package:
- create workspace + src folder: " mkdir -p ~/my_ws/src "
- go into src and create package: " cd ~/my_ws/src "
  " ros2 pkg create my_pkg_name --build-type ament_python --dependencies rclpy example_interfaces "
- add clean .gitignore in workspace root (prevents 900MB+ VS Code cache & build files from breaking GitHub):
  " printf "build/\ninstall/\nlog/\n.vscode/\n*.vc.db\n__pycache__/\n*.pyc\n" > ~/my_ws/.gitignore "
- build from workspace root (NEVER inside src!): " cd ~/my_ws " -> " colcon build --symlink-install "
- auto-source in every new terminal (use local_setup.bash when adding extra workspaces alongside ros2_ws):
  " echo "source ~/my_ws/install/local_setup.bash" >> ~/.bashrc "
  " source ~/.bashrc "
- (if you ever typo a path in ~/.bashrc): " sed -i '/wrong_ws_name/d' ~/.bashrc " -> " source ~/.bashrc "
----------------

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
Section 5 — Topics (Subscriber, Pub/Sub Relay & CLI Commands):

[Setup — same for every new node]
- go to nodes folder: " cd ~/ros2_ws/src/my_py_pkg/my_py_pkg/ " -> ls
- create & make executable: " touch node_name.py " -> " chmod +x node_name.py "
- open VS Code from src: " cd ~/ros2_ws/src " -> " code . " -> paste template -> modify class & node names
- check message fields in terminal: " ros2 interface show example_interfaces/msg/Int64 " (or String, Float64, Bool)
- import msg at top of file: " from example_interfaces.msg import Int64 " (confirm example_interfaces is in package.xml)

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
[Subscriber Only — listens and reacts, NO timer needed]
- Create subscriber in __init__ (8 spaces): "
        self.subscriber_ = self.create_subscription(
            Int64, "topic_name", self.callback_topic_name, 10)
        self.get_logger().info("Node has been started.")
    "
- Create callback inside class (4 spaces, aligned with def __init__): "
    def callback_topic_name(self, msg: Int64):
        self.get_logger().info(str(msg.data))
    "

[Subscriber + Publisher Relay — like number_counter]
- In __init__ (8 spaces): create memory variable + publisher + subscriber: "
        self.counter_ = 0
        self.publisher_ = self.create_publisher(Int64, "out_topic", 10)
        self.subscriber_ = self.create_subscription(
            Int64, "in_topic", self.callback_in_topic, 10)
    "
- In callback (4 spaces): update memory -> pack new msg -> publish: "
    def callback_in_topic(self, msg: Int64):
        self.counter_ += msg.data
        new_msg = Int64()
        new_msg.data = self.counter_
        self.publisher_.publish(new_msg)
    "

[Register, Build & Run]
- Add executable in setup.py (console_scripts): "node_name = my_py_pkg.node_name:main",
- Build from workspace root (NEVER inside src!): "cd ~/ros2_ws" -> "colcon build --packages-select my_py_pkg --symlink-install"
- Reload terminals: " source ~/.bashrc " (or open new terminal)
- Run node: " ros2 run my_py_pkg node_name "

[Topic Debug Commands (while nodes are running)]
- list active nodes / topics: " ros2 node list " | " ros2 topic list "
- watch live messages on a topic: "ros2 topic echo /topic_name"
- see msg type & who is pub/sub: "ros2 topic info /topic_name"
- check publish speed (Hz): "ros2 topic hz /topic_name"
- visual map of all nodes & topics: "rqt_graph"
- publish a fake message from terminal (great for testing subscribers):
  " ros2 topic pub -r 1 /topic_name example_interfaces/msg/Int64 "{data: 2}" "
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
Section 7 — Custom Interfaces:
- create package in the src file "cd ros2_ws/src" -> "ros2 pkg create {package_name}"
- go to the package folder and remove unneccesary stuff "cd ros2_ws/src/package_name" -> "ls" -> "rm -r include/ src/"
- edit package.xml, add 3 lines
- edit CMakelist.txt
- create and msg folder "mkdir msg"
- create a new interface inside the msg folder "cd msg/" ->  "touch HardwareStatus.msg"
#you can use primative or from other packages, for simplicity this time im using primative
- open VsCode and inside the HardwareStatus tab put:
-float64 temperature
-bool are_motors_ready
-string debug_message
- save everything, add the path to CMakeList "msg/HardwareStatus.msg"
- colcon build
- source and check interface show
----------------