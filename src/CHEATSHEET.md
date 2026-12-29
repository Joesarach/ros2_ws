<details open>
<summary style="cursor:pointer; border-bottom:2px solid #FFD166; padding-bottom:8px; margin:24px 0 18px 0;"><span style="display:inline-flex; align-items:center; gap:14px; vertical-align:middle;"><span style="color:#FFD166; font-size:2.2em; font-weight:800; line-height:1;">01</span><span style="display:inline-flex; flex-direction:column; line-height:1.2;"><span style="color:#FFD166; font-size:0.7em; font-weight:700; letter-spacing:0.16em;">CORE</span><span style="font-size:1.4em; font-weight:700;">Quick Shortcuts &amp; Build Commands</span></span></span></summary>

<div style="border-left:3px solid #6CB6FF; padding-left:14px; margin:16px 0;">

<b style="color:#6CB6FF; font-size:0.78em; letter-spacing:0.1em;">VS CODE &amp; TERMINAL</b> &nbsp;**Everyday Shortcuts &amp; Tools**

| Action | Shortcut / Command | Notes |
| :--- | :--- | :--- |
| Comment / uncomment | <kbd>Ctrl</kbd> + <kbd>/</kbd> | VS Code |
| Save file | <kbd>Ctrl</kbd> + <kbd>S</kbd> | VS Code |
| Go up 2 folders | `cd ../..` | Terminal |
| Live Python edits | `--symlink-install` | Still rebuild after new files, `setup.py`, or `.msg`/`.srv` edits |
| Visualize live graph | `rqt` or `rqt_graph` | Run in a sourced terminal while nodes are active |

</div>

<div style="border-left:3px solid #3DD68C; padding-left:14px; margin:16px 0;">

<b style="color:#3DD68C; font-size:0.78em; letter-spacing:0.1em;">TERMINAL</b> &nbsp;**Build Commands**

```bash
cd ~/ros2_ws                                               # 1. go to workspace root
colcon build                                               # build all packages
colcon build --packages-select my_py_pkg                   # build only one package
colcon build --packages-select my_py_pkg --symlink-install # build + live Python edits
source ~/.bashrc                                           # 2. reload current terminal
```

</div>

<div style="border-left:3px solid #FF6B6B; padding-left:14px; margin:10px 0 20px 0;">

<b style="color:#FF6B6B; font-size:0.8em; letter-spacing:0.08em;">⚠ GOTCHA</b> — ALWAYS run `colcon build` from workspace root (`~/ros2_ws`), NEVER inside `src/`.

</div>

</details>

<details open>
<summary style="cursor:pointer; border-bottom:2px solid #FFD166; padding-bottom:8px; margin:44px 0 18px 0;"><span style="display:inline-flex; align-items:center; gap:14px; vertical-align:middle;"><span style="color:#FFD166; font-size:2.2em; font-weight:800; line-height:1;">02</span><span style="display:inline-flex; flex-direction:column; line-height:1.2;"><span style="color:#FFD166; font-size:0.7em; font-weight:700; letter-spacing:0.16em;">SETUP</span><span style="font-size:1.4em; font-weight:700;">Create a New ROS 2 Workspace &amp; Python Package</span></span></span></summary>

<div style="border-left:3px solid #3DD68C; padding-left:14px; margin:16px 0;">

<b style="color:#FFD166;">01</b> &nbsp;<b style="color:#3DD68C; font-size:0.78em; letter-spacing:0.1em;">TERMINAL</b> &nbsp;**Full workspace &amp; package setup in order**

```bash
mkdir -p ~/my_ws/src                                       # 1. create ws + src/ (-p = parent dirs)
cd ~/my_ws/src                                             # 2. move into src/

# 3. create Python package with common dependencies
ros2 pkg create my_pkg_name --build-type ament_python --dependencies rclpy example_interfaces

# 4. create .gitignore in workspace root (blocks build files & 900MB+ VS Code cache from GitHub)
printf "build/\ninstall/\nlog/\n.vscode/\n*.vc.db\n__pycache__/\n*.pyc\n" > ~/my_ws/.gitignore

cd ~/my_ws                                                 # 5. back to workspace root
colcon build --symlink-install                             # 6. initial build

# 7. auto-source in every new terminal (use local_setup.bash for extra workspaces alongside ros2_ws)
echo "source ~/my_ws/install/local_setup.bash" >> ~/.bashrc
source ~/.bashrc                                           # 8. apply ~/.bashrc now
```

</div>

<div style="border-left:3px solid #3DD68C; padding-left:14px; margin:16px 0;">

<b style="color:#FFD166;">02</b> &nbsp;<b style="color:#3DD68C; font-size:0.78em; letter-spacing:0.1em;">TERMINAL</b> &nbsp;**Remove a typo'd workspace line from `~/.bashrc`**

```bash
sed -i '/wrong_ws_name/d' ~/.bashrc                        # 1. delete matching line
source ~/.bashrc                                           # 2. reload terminal
```

</div>

</details>

<details open>
<summary style="cursor:pointer; border-bottom:2px solid #FFD166; padding-bottom:8px; margin:44px 0 18px 0;"><span style="display:inline-flex; align-items:center; gap:14px; vertical-align:middle;"><span style="color:#FFD166; font-size:2.2em; font-weight:800; line-height:1;">03</span><span style="display:inline-flex; flex-direction:column; line-height:1.2;"><span style="color:#FFD166; font-size:0.7em; font-weight:700; letter-spacing:0.16em;">TEMPLATES</span><span style="font-size:1.4em; font-weight:700;">OOP Node Templates</span></span></span></summary>

<div style="border-left:3px solid #6CB6FF; padding-left:14px; margin:16px 0;">

<b style="color:#6CB6FF; font-size:0.78em; letter-spacing:0.1em;">VS CODE</b> &nbsp;**Python (`template_python_node.py`)**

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

</div>

<div style="border-left:3px solid #6CB6FF; padding-left:14px; margin:16px 0;">

<b style="color:#6CB6FF; font-size:0.78em; letter-spacing:0.1em;">VS CODE</b> &nbsp;**C++ (`template_cpp_node.cpp`)**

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

</div>

</details>

<details open>
<summary style="cursor:pointer; border-bottom:2px solid #FFD166; padding-bottom:8px; margin:44px 0 18px 0;"><span style="display:inline-flex; align-items:center; gap:14px; vertical-align:middle;"><span style="color:#FFD166; font-size:2.2em; font-weight:800; line-height:1;">04</span><span style="display:inline-flex; flex-direction:column; line-height:1.2;"><span style="color:#FFD166; font-size:0.7em; font-weight:700; letter-spacing:0.16em;">CLI &amp; TESTING</span><span style="font-size:1.4em; font-weight:700;">Remapping, Renaming &amp; Turtlesim</span></span></span></summary>

<div style="border-left:3px solid #3DD68C; padding-left:14px; margin:16px 0;">

<b style="color:#FFD166;">01</b> &nbsp;<b style="color:#3DD68C; font-size:0.78em; letter-spacing:0.1em;">TERMINAL</b> &nbsp;**Rename nodes (`__node:=`) and remap topics (`old:=new`) at runtime**

```bash
# Rename a node without changing code
ros2 run my_py_pkg py_node --ros-args -r __node:=abc

# Rename node + remap its topic (both pub and sub must use the same new topic name)
ros2 run my_py_pkg robot_news_station --ros-args -r __node:=my_station -r robot_news:=my_news
ros2 run my_py_pkg smartphone --ros-args -r __node:=smartphone3 -r robot_news:=my_news
```

</div>

<div style="border-left:3px solid #3DD68C; padding-left:14px; margin:16px 0;">

<b style="color:#FFD166;">02</b> &nbsp;<b style="color:#3DD68C; font-size:0.78em; letter-spacing:0.1em;">TERMINAL</b> &nbsp;**Turtlesim quick test**

```bash
ros2 run turtlesim turtlesim_node                          # start turtle window
ros2 run turtlesim turtle_teleop_key                       # drive turtle with arrow keys

# Publish velocity commands at 2 Hz directly from terminal:
ros2 topic pub -r 2 /turtle1/cmd_vel geometry_msgs/msg/Twist "{linear: {x: 1.0}, angular: {z: 1.0}}"
```

</div>

</details>

<details open>
<summary style="cursor:pointer; border-bottom:2px solid #FFD166; padding-bottom:8px; margin:44px 0 18px 0;"><span style="display:inline-flex; align-items:center; gap:14px; vertical-align:middle;"><span style="color:#FFD166; font-size:2.2em; font-weight:800; line-height:1;">05</span><span style="display:inline-flex; flex-direction:column; line-height:1.2;"><span style="color:#FFD166; font-size:0.7em; font-weight:700; letter-spacing:0.16em;">SECTION</span><span style="font-size:1.4em; font-weight:700;">Topics (Publisher, Subscriber &amp; Relay)</span></span></span></summary>

<div style="border-left:3px solid #3DD68C; padding-left:14px; margin:16px 0;">

<b style="color:#FFD166;">01</b> &nbsp;<b style="color:#3DD68C; font-size:0.78em; letter-spacing:0.1em;">TERMINAL</b> &nbsp;**Create a new Python node &amp; inspect the message** (same setup for every new node)

```bash
cd ~/ros2_ws/src/my_py_pkg/my_py_pkg                       # 1. inner Python nodes folder
ls                                                         # 2. list existing nodes
touch node_name.py                                         # 3. create empty Python file
chmod +x node_name.py                                      # 4. make executable (+x)
ros2 interface show example_interfaces/msg/Int64           # 5. check fields (or String, Float64, Bool)
cd ~/ros2_ws/src && code .                                 # 6. open VS Code in src/
```

</div>

<div style="border-left:3px solid #6CB6FF; padding-left:14px; margin:16px 0;">

<b style="color:#FFD166;">02</b> &nbsp;<b style="color:#6CB6FF; font-size:0.78em; letter-spacing:0.1em;">VS CODE</b> &nbsp;**Setup the file**

Open `node_name.py`, paste the Python OOP template, rename class + node, confirm `example_interfaces` is in `package.xml`, and add the import at the top:

```python
from example_interfaces.msg import Int64
```

</div>

<div style="border-left:3px solid #6CB6FF; padding-left:14px; margin:16px 0;">

<b style="color:#FFD166;">03A</b> &nbsp;<b style="color:#6CB6FF; font-size:0.78em; letter-spacing:0.1em;">VS CODE</b> &nbsp;**Publisher (uses a timer)**

Inside `__init__` (8 spaces):

```python
        self.number_ = 2
        self.number_publisher_ = self.create_publisher(Int64, "number", 10)
        self.number_timer_ = self.create_timer(1.0, self.publish_number)
        self.get_logger().info("Number publisher has been started.")
```

Callback inside class (4 spaces, aligned with `def __init__`):

```python
    def publish_number(self):
        msg = Int64()
        msg.data = self.number_
        self.number_publisher_.publish(msg)
```

</div>

<div style="border-left:3px solid #6CB6FF; padding-left:14px; margin:16px 0;">

<b style="color:#FFD166;">03B</b> &nbsp;<b style="color:#6CB6FF; font-size:0.78em; letter-spacing:0.1em;">VS CODE</b> &nbsp;**Subscriber Only (listens &amp; reacts — NO timer needed)**

Inside `__init__` (8 spaces):

```python
        self.subscriber_ = self.create_subscription(
            Int64, "topic_name", self.callback_topic_name, 10)
        self.get_logger().info("Node has been started.")
```

Callback inside class (4 spaces):

```python
    def callback_topic_name(self, msg: Int64):
        self.get_logger().info(str(msg.data))
```

</div>

<div style="border-left:3px solid #6CB6FF; padding-left:14px; margin:16px 0;">

<b style="color:#FFD166;">03C</b> &nbsp;<b style="color:#6CB6FF; font-size:0.78em; letter-spacing:0.1em;">VS CODE</b> &nbsp;**Subscriber + Publisher Relay (like `number_counter`)**

Inside `__init__` (8 spaces):

```python
        self.counter_ = 0
        self.publisher_ = self.create_publisher(Int64, "out_topic", 10)
        self.subscriber_ = self.create_subscription(
            Int64, "in_topic", self.callback_in_topic, 10)
```

Callback inside class (4 spaces):

```python
    def callback_in_topic(self, msg: Int64):
        self.counter_ += msg.data
        new_msg = Int64()
        new_msg.data = self.counter_
        self.publisher_.publish(new_msg)
```

</div>

<div style="margin:24px 0 8px 0;">
<b style="color:#FFD166;">04</b> &nbsp;**Register, build, source &amp; run**
</div>

<div style="border-left:3px solid #6CB6FF; padding-left:14px; margin:12px 0;">

<b style="color:#6CB6FF; font-size:0.78em; letter-spacing:0.1em;">VS CODE</b> &nbsp;Open `~/ros2_ws/src/my_py_pkg/setup.py`, add under `'console_scripts'` · save with <kbd>Ctrl</kbd> + <kbd>S</kbd>:

```python
"node_name = my_py_pkg.node_name:main",
```

</div>

<div style="border-left:3px solid #3DD68C; padding-left:14px; margin:12px 0;">

<b style="color:#3DD68C; font-size:0.78em; letter-spacing:0.1em;">TERMINAL</b> &nbsp;Build from workspace root, reload, and run:

```bash
cd ~/ros2_ws                                               # 1. workspace root
colcon build --packages-select my_py_pkg --symlink-install # 2. build package
source ~/.bashrc                                           # 3. reload terminal
ros2 run my_py_pkg node_name                               # 4. run the node
```

</div>

<div style="border-left:3px solid #3DD68C; padding-left:14px; margin:18px 0;">

<b style="color:#FFD166;">05</b> &nbsp;<b style="color:#3DD68C; font-size:0.78em; letter-spacing:0.1em;">TERMINAL</b> &nbsp;**Topic debug commands** (run in another terminal while nodes are active)

```bash
ros2 node list                                             # list running nodes
ros2 topic list                                            # list active topics
ros2 topic echo /topic_name                                # print live messages
ros2 topic info /topic_name                                # msg type + pub/sub count
ros2 topic hz /topic_name                                  # check publish rate (Hz)
rqt_graph                                                  # visual node/topic map

# Publish a fake message at 1 Hz to test subscribers:
ros2 topic pub -r 1 /topic_name example_interfaces/msg/Int64 "{data: 2}"
```

</div>

</details>

<details open>
<summary style="cursor:pointer; border-bottom:2px solid #FFD166; padding-bottom:8px; margin:44px 0 18px 0;"><span style="display:inline-flex; align-items:center; gap:14px; vertical-align:middle;"><span style="color:#FFD166; font-size:2.2em; font-weight:800; line-height:1;">06</span><span style="display:inline-flex; flex-direction:column; line-height:1.2;"><span style="color:#FFD166; font-size:0.7em; font-weight:700; letter-spacing:0.16em;">SECTION</span><span style="font-size:1.4em; font-weight:700;">Services (Server &amp; CLI Discovery)</span></span></span></summary>

<div style="border-left:3px solid #3DD68C; padding-left:14px; margin:16px 0;">

<b style="color:#FFD166;">01</b> &nbsp;<b style="color:#3DD68C; font-size:0.78em; letter-spacing:0.1em;">TERMINAL</b> &nbsp;**Check the service interface &amp; create the server file**

```bash
ros2 interface show example_interfaces/srv/AddTwoInts      # 1. check req (above ---) & res (below)
cd ~/ros2_ws/src/my_py_pkg/my_py_pkg                       # 2. inner Python nodes folder
ls                                                         # 3. list existing nodes
touch add_two_ints_server.py                               # 4. create empty server file
chmod +x add_two_ints_server.py                            # 5. make executable (+x)
cd ~/ros2_ws/src && code .                                 # 6. open VS Code in src/
```

</div>

<div style="border-left:3px solid #6CB6FF; padding-left:14px; margin:16px 0;">

<b style="color:#FFD166;">02</b> &nbsp;<b style="color:#6CB6FF; font-size:0.78em; letter-spacing:0.1em;">VS CODE</b> &nbsp;**Write the Service Server** · save with <kbd>Ctrl</kbd> + <kbd>S</kbd>

Paste the Python OOP template, confirm `example_interfaces` is in `package.xml`, and rename to `AddTwoIntsServerNode` / `"add_two_ints_server"`.

Top import:

```python
from example_interfaces.srv import AddTwoInts
```

Inside `__init__` (8 spaces — NO queue size `10`):

```python
        self.server_ = self.create_service(
            AddTwoInts, "add_two_ints", self.callback_add_two_ints)
        self.get_logger().info("Add Two Ints server has been started.")
```

Callback inside class (4 spaces — MUST end with `return response`):

```python
    def callback_add_two_ints(self, request: AddTwoInts.Request, response: AddTwoInts.Response):
        response.sum = request.a + request.b
        self.get_logger().info(str(request.a) + " + " +
                               str(request.b) + " = " + str(response.sum))
        return response
```

</div>

<div style="margin:24px 0 8px 0;">
<b style="color:#FFD166;">03</b> &nbsp;**Register, build, run &amp; call**
</div>

<div style="border-left:3px solid #6CB6FF; padding-left:14px; margin:12px 0;">

<b style="color:#6CB6FF; font-size:0.78em; letter-spacing:0.1em;">VS CODE</b> &nbsp;Open `~/ros2_ws/src/my_py_pkg/setup.py`, add under `'console_scripts'` · save with <kbd>Ctrl</kbd> + <kbd>S</kbd>:

```python
"add_two_ints_server = my_py_pkg.add_two_ints_server:main",
```

</div>

<div style="border-left:3px solid #3DD68C; padding-left:14px; margin:12px 0;">

<b style="color:#3DD68C; font-size:0.78em; letter-spacing:0.1em;">TERMINAL 1</b> &nbsp;Build, reload, and start server:

```bash
cd ~/ros2_ws                                               # 1. workspace root
colcon build --packages-select my_py_pkg --symlink-install # 2. build package
source ~/.bashrc                                           # 3. reload terminal
ros2 run my_py_pkg add_two_ints_server                     # 4. start service server
```

</div>

<div style="border-left:3px solid #3DD68C; padding-left:14px; margin:12px 0;">

<b style="color:#3DD68C; font-size:0.78em; letter-spacing:0.1em;">TERMINAL 2</b> &nbsp;Call the running service:

```bash
ros2 service call /add_two_ints example_interfaces/srv/AddTwoInts "{a: 3, b: 7}"
```

</div>

<div style="border-left:3px solid #3DD68C; padding-left:14px; margin:18px 0;">

<b style="color:#FFD166;">04</b> &nbsp;<b style="color:#3DD68C; font-size:0.78em; letter-spacing:0.1em;">TERMINAL</b> &nbsp;**Discover &amp; call ANY unknown service** (e.g., Turtlesim, without opening code)

```bash
ros2 service list                                          # 1. list all active services
ros2 service type /service_name                            # 2. find service interface path
ros2 interface show <interface_path>                       # 3. view request fields (above ---)
ros2 service call /service_name <interface_path> "{...}"   # 4. call service with those fields
```

</div>

</details>

<details open>
<summary style="cursor:pointer; border-bottom:2px solid #FFD166; padding-bottom:8px; margin:44px 0 18px 0;"><span style="display:inline-flex; align-items:center; gap:14px; vertical-align:middle;"><span style="color:#FFD166; font-size:2.2em; font-weight:800; line-height:1;">07</span><span style="display:inline-flex; flex-direction:column; line-height:1.2;"><span style="color:#FFD166; font-size:0.7em; font-weight:700; letter-spacing:0.16em;">SECTION</span><span style="font-size:1.4em; font-weight:700;">Custom Interfaces (.msg &amp; .srv)</span></span></span></summary>

<div style="border-left:3px solid #3DD68C; padding-left:14px; margin:16px 0;">

<b style="color:#FFD166;">01</b> &nbsp;<b style="color:#3DD68C; font-size:0.78em; letter-spacing:0.1em;">TERMINAL</b> &nbsp;**Create &amp; clean the interface package**

```bash
cd ~/ros2_ws/src                       # 1. go to src/ folder
ros2 pkg create my_robot_interfaces    # 2. ament_cmake interface pkg
cd ~/ros2_ws/src/my_robot_interfaces   # 3. move into new package
ls                                     # 4. view generated folders
rm -rf include/ src/                   # 5. delete C++ dirs (-r -f)
mkdir msg srv                          # 6. create msg/ & srv/ folders
```

</div>

<div style="border-left:3px solid #FF6B6B; padding-left:14px; margin:10px 0 20px 0;">

<b style="color:#FF6B6B; font-size:0.8em; letter-spacing:0.08em;">⚠ GOTCHA</b> — MUST use default `ament_cmake` (do NOT pass `--build-type ament_python`).

</div>

<div style="border-left:3px solid #3DD68C; padding-left:14px; margin:16px 0;">

<b style="color:#FFD166;">02</b> &nbsp;<b style="color:#3DD68C; font-size:0.78em; letter-spacing:0.1em;">TERMINAL</b> &nbsp;**Create the `.msg` and `.srv` files** · or right-click `msg/` or `srv/` in VS Code → **New File**

| Rule | Format | Example |
| :--- | :--- | :--- |
| Filename | `PascalCase` (no `_`) | `HardwareStatus.msg` |
| Field name | `snake_case` | `are_motors_ready` |
| Primitives | `bool`, `int64`, `float64`, `string`, `int64[]` | `float64 temperature` |

```bash
cd ~/ros2_ws/src/my_robot_interfaces   # 1. pkg root
touch msg/HardwareStatus.msg           # 2. empty .msg file
touch srv/ComputeRectangleArea.srv     # 3. empty .srv file
```

</div>

<div style="border-left:3px solid #6CB6FF; padding-left:14px; margin:16px 0;">

<b style="color:#FFD166;">03</b> &nbsp;<b style="color:#6CB6FF; font-size:0.78em; letter-spacing:0.1em;">VS CODE</b> &nbsp;**Fill in your `.msg` / `.srv` files** · save with <kbd>Ctrl</kbd> + <kbd>S</kbd>

Open `~/ros2_ws/src/my_robot_interfaces/msg/HardwareStatus.msg` (Topics — one-way):

```text
float64 temperature
bool are_motors_ready
string debug_message
```

Open `~/ros2_ws/src/my_robot_interfaces/srv/ComputeRectangleArea.srv` (Services — Request above `---`, Response below):

```text
float64 length
float64 width
---
float64 area
```

</div>

<div style="border-left:3px solid #6CB6FF; padding-left:14px; margin:16px 0;">

<b style="color:#FFD166;">04</b> &nbsp;<b style="color:#6CB6FF; font-size:0.78em; letter-spacing:0.1em;">VS CODE</b> &nbsp;**Edit `package.xml`** · save with <kbd>Ctrl</kbd> + <kbd>S</kbd>

Open `~/ros2_ws/src/my_robot_interfaces/package.xml` and add these 3 lines right under `<buildtool_depend>ament_cmake</buildtool_depend>`:

```xml
  <buildtool_depend>rosidl_default_generators</buildtool_depend>
  <exec_depend>rosidl_default_runtime</exec_depend>
  <member_of_group>rosidl_interface_packages</member_of_group>
```

</div>

<div style="border-left:3px solid #6CB6FF; padding-left:14px; margin:16px 0;">

<b style="color:#FFD166;">05</b> &nbsp;<b style="color:#6CB6FF; font-size:0.78em; letter-spacing:0.1em;">VS CODE</b> &nbsp;**Edit `CMakeLists.txt`** · save with <kbd>Ctrl</kbd> + <kbd>S</kbd>

Open `~/ros2_ws/src/my_robot_interfaces/CMakeLists.txt`. Keep the top lines (`cmake_minimum_required`, `project`, compiler flags), optionally delete `if(BUILD_TESTING)...endif()`, and list **every** `.msg` and `.srv` file:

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

</div>

<div style="border-left:3px solid #FFD166; padding-left:14px; margin:10px 0 20px 0;">

<b style="color:#FFD166; font-size:0.8em; letter-spacing:0.08em;">→ TIP</b> — For types from another package (e.g., `geometry_msgs`), add `<depend>geometry_msgs</depend>` in `package.xml`, `find_package(geometry_msgs REQUIRED)` in `CMakeLists.txt`, and `DEPENDENCIES geometry_msgs` inside `rosidl_generate_interfaces(...)`.

</div>

<div style="border-left:3px solid #3DD68C; padding-left:14px; margin:16px 0;">

<b style="color:#FFD166;">06</b> &nbsp;<b style="color:#3DD68C; font-size:0.78em; letter-spacing:0.1em;">TERMINAL</b> &nbsp;**Build, source &amp; verify**

```bash
cd ~/ros2_ws                                        # 1. workspace root
colcon build --packages-select my_robot_interfaces  # 2. compile interfaces
source ~/.bashrc                                    # 3. reload terminal

# 4–5. verify custom .msg & .srv fields
ros2 interface show my_robot_interfaces/msg/HardwareStatus
ros2 interface show my_robot_interfaces/srv/ComputeRectangleArea
# 6. list all interfaces in this package
ros2 interface package my_robot_interfaces
```

</div>

<div style="border-left:3px solid #FF6B6B; padding-left:14px; margin:10px 0 20px 0;">

<b style="color:#FF6B6B; font-size:0.8em; letter-spacing:0.08em;">⚠ GOTCHA</b> — Always build from `~/ros2_ws` and **re-run after every `.msg` or `.srv` edit** (no `--symlink-install` shortcut for interfaces).

</div>

<div style="margin:24px 0 8px 0;">
<b style="color:#FFD166;">07</b> &nbsp;**Use your custom interface in a Python node (`my_py_pkg`)**
</div>

<div style="border-left:3px solid #6CB6FF; padding-left:14px; margin:12px 0;">

<b style="color:#6CB6FF; font-size:0.78em; letter-spacing:0.1em;">VS CODE</b> &nbsp;Open `~/ros2_ws/src/my_py_pkg/package.xml` and add:

```xml
  <depend>my_robot_interfaces</depend>
```

</div>

<div style="border-left:3px solid #3DD68C; padding-left:14px; margin:12px 0;">

<b style="color:#3DD68C; font-size:0.78em; letter-spacing:0.1em;">TERMINAL</b> &nbsp;Create &amp; make executable inside the inner package folder:

```bash
cd ~/ros2_ws/src/my_py_pkg/my_py_pkg    # 1. inner Python folder
touch hardware_status_publisher.py       # 2. create empty node
chmod +x hardware_status_publisher.py    # 3. make executable (+x)
```

</div>

<div style="border-left:3px solid #6CB6FF; padding-left:14px; margin:12px 0;">

<b style="color:#6CB6FF; font-size:0.78em; letter-spacing:0.1em;">VS CODE</b> &nbsp;Import and use inside `hardware_status_publisher.py`:

```python
from my_robot_interfaces.msg import HardwareStatus
from my_robot_interfaces.srv import ComputeRectangleArea

msg = HardwareStatus()
msg.temperature = 43.7
msg.are_motors_ready = True
msg.debug_message = "Nothing special"
self.hw_status_pub_.publish(msg)
```

</div>

<div style="border-left:3px solid #6CB6FF; padding-left:14px; margin:12px 0;">

<b style="color:#6CB6FF; font-size:0.78em; letter-spacing:0.1em;">VS CODE</b> &nbsp;Register in `~/ros2_ws/src/my_py_pkg/setup.py` under `'console_scripts'` · save with <kbd>Ctrl</kbd> + <kbd>S</kbd>:

```python
"hw_status_publisher = my_py_pkg.hardware_status_publisher:main",
```

</div>

<div style="border-left:3px solid #3DD68C; padding-left:14px; margin:12px 0;">

<b style="color:#3DD68C; font-size:0.78em; letter-spacing:0.1em;">TERMINAL</b> &nbsp;Rebuild `my_py_pkg`, source, and run:

```bash
cd ~/ros2_ws                                               # 1. workspace root
colcon build --packages-select my_py_pkg --symlink-install # 2. build Python pkg
source ~/.bashrc                                           # 3. reload terminal
ros2 run my_py_pkg hw_status_publisher                     # 4. run the node
```

</div>

</div>

</details>
<details open>
<summary style="cursor:pointer; border-bottom:2px solid #FFD166; padding-bottom:8px; margin:44px 0 18px 0;"><span style="display:inline-flex; align-items:center; gap:14px; vertical-align:middle;"><span style="color:#FFD166; font-size:2.2em; font-weight:800; line-height:1;">08</span><span style="display:inline-flex; flex-direction:column; line-height:1.2;"><span style="color:#FFD166; font-size:0.7em; font-weight:700; letter-spacing:0.16em;">SECTION</span><span style="font-size:1.4em; font-weight:700;">Parameters (Python, CLI &amp; YAML Files)</span></span></span></summary>

Parameters are settings you pass into a node at startup (or change at runtime) so you can reuse the same node with different configs without editing code.

<div style="border-left:3px solid #6CB6FF; padding-left:14px; margin:16px 0;">

<b style="color:#FFD166;">01</b> &nbsp;<b style="color:#6CB6FF; font-size:0.78em; letter-spacing:0.1em;">VS CODE</b> &nbsp;**Declare &amp; read parameters in a Python node** · save with <kbd>Ctrl</kbd> + <kbd>S</kbd>

Always declare parameters inside `__init__` (8 spaces) with a **default value** — ROS 2 locks the parameter's data type from this default (`int`, `float`, `str`, `bool`, or array like `[0, 0, 0]`).
Example (`~/ros2_ws/src/my_py_pkg/my_py_pkg/number_publisher.py`):
```python
        # 1. Declare with default values (locks the data type!)
        self.declare_parameter("number", 2)
        self.declare_parameter("timer_period", 1.0)

        # 2. Read values into node memory (.value is required!)
        self.number_ = self.get_parameter("number").value
        self.timer_period_ = self.get_parameter("timer_period").value
```
</div>

<div style="border-left:3px solid #3DD68C; padding-left:14px; margin:16px 0;">

<b style="color:#FFD166;">02</b> &nbsp;<b style="color:#3DD68C; font-size:0.78em; letter-spacing:0.1em;">TERMINAL</b> &nbsp;**Pass parameters when starting a node (`-p`)**

Use `--ros-args` followed by `-p param_name:=value` for each parameter (values **must** match the declared type, e.g., `1.0` for float, not `1`):
```bash
# 1. Pass single or multiple parameters to your node
ros2 run my_py_pkg number_publisher --ros-args -p number:=3 -p timer_period:=0.5

# 2. Turtlesim example (override background blue channel)
ros2 run turtlesim turtlesim_node --ros-args -p background_b:=0
```
</div>

<div style="border-left:3px solid #3DD68C; padding-left:14px; margin:16px 0;">

<b style="color:#FFD166;">03</b> &nbsp;<b style="color:#3DD68C; font-size:0.78em; letter-spacing:0.1em;">TERMINAL</b> &nbsp;**Inspect &amp; modify parameters on a running node**
```bash
ros2 param list                                 # 1. list all active nodes & their parameters
ros2 param get /turtlesim background_b          # 2. read a param (needs BOTH /node_name and param_name)
ros2 param set /turtlesim background_b 0        # 3. change a parameter live while node is running
ros2 param dump /turtlesim                      # 4. print node's current params in ready-to-use YAML format
```
</div>

<div style="border-left:3px solid #3DD68C; padding-left:14px; margin:16px 0;">

<b style="color:#FFD166;">04</b> &nbsp;<b style="color:#3DD68C; font-size:0.78em; letter-spacing:0.1em;">TERMINAL</b> &nbsp;**Create a YAML parameter file** (best for many params or multiple copies of the same node)

</b> &nbsp;Create folder &amp; file (outside `ros2_ws`, or anywhere you want):
```bash
mkdir -p ~/yaml_params                          # 1. create folder (-p avoids error if it exists)
cd ~/yaml_params                                # 2. move into folder
touch number_params.yaml                        # 3. create empty YAML file
gedit number_params.yaml                        # 4. open in editor (or: code number_params.yaml)
```
</div>

<div style="border-left:3px solid #6CB6FF; padding-left:14px; margin:12px 0;">

<b style="color:#6CB6FF; font-size:0.78em; letter-spacing:0.1em;">VS CODE / GEDIT</b> &nbsp;Define parameters · save with <kbd>Ctrl</kbd> + <kbd>S</kbd>:

**Strict YAML rules (violating any of these will silently fail or crash):**
- Use **2-space indentation** (never tabs).
- `ros__parameters:` MUST have a **double underscore** (`__`) and a **trailing colon** (`:`).
- Always put a **space after every colon** (`number: 5`, NOT `number:5`).
- The top line (`/number_publisher1:`) MUST match the exact node name from `ros2 node list` (or use `/**:` to apply to *any* node).

```yaml
/number_publisher1:
  ros__parameters:
    number: 5
    timer_period: 0.7

/number_publisher2:
  ros__parameters:
    number: 3
    timer_period: 1.0
```
</div>

<div style="border-left:3px solid #3DD68C; padding-left:14px; margin:16px 0;">

<b style="color:#FFD166;">05</b> &nbsp;<b style="color:#3DD68C; font-size:0.78em; letter-spacing:0.1em;">TERMINAL</b> &nbsp;**Load a YAML file at runtime (`--params-file`)**
```bash
# 1. Load YAML for a node whose default name is inside the file
ros2 run my_py_pkg number_publisher --ros-args --params-file ~/yaml_params/number_params.yaml

# 2. Rename the node (-r __node:=...) to pick a specific block (NO spaces in node name!)
ros2 run my_py_pkg number_publisher --ros-args -r __node:=number_publisher1 --params-file ~/yaml_params/number_params.yaml
ros2 run my_py_pkg number_publisher --ros-args -r __node:=number_publisher2 --params-file ~/yaml_params/number_params.yaml
```
</div>

</details>




<details open>
<summary style="cursor:pointer; border-bottom:2px solid #FFD166; padding-bottom:8px; margin:44px 0 18px 0;"><span style="display:inline-flex; align-items:center; gap:14px; vertical-align:middle;"><span style="color:#FFD166; font-size:2.2em; font-weight:800; line-height:1;">09</span><span style="display:inline-flex; flex-direction:column; line-height:1.2;"><span style="color:#FFD166; font-size:0.7em; font-weight:700; letter-spacing:0.16em;">SECTION</span><span style="font-size:1.4em; font-weight:700;">Launch Files (XML, Python, Remapping &amp; Config YAML)</span></span></span></summary>

Launch files start multiple nodes across different packages in one terminal. (Swap `my_robot_bringup` for your own `<robot_name>_bringup` package name.)

<div style="border-left:3px solid #3DD68C; padding-left:14px; margin:16px 0;">

<b style="color:#FFD166;">01</b> &nbsp;<b style="color:#3DD68C; font-size:0.78em; letter-spacing:0.1em;">TERMINAL</b> &nbsp; **Create &amp; clean the bringup package**
```bash
cd ~/ros2_ws/src                                  # 1. go to src/ folder
ros2 pkg create my_robot_bringup                  # 2. create pkg (--build-type ament_cmake is optional; it's the automatic default)
cd ~/ros2_ws/src/my_robot_bringup                 # 3. move into new package
ls                                                # 4. check default folders
rm -rf include/ src/                              # 5. remove unused C++ folders
mkdir launch                                      # 6. create launch/ folder
touch launch/number_app.launch.xml                # 7. create launch FILE inside launch/ (or .launch.py)
code ~/ros2_ws                                    # 8. open workspace root in VS Code
```

</div>

<div style="border-left:3px solid #6CB6FF; padding-left:14px; margin:16px 0;">

<b style="color:#FFD166;">02</b> &nbsp;<b style="color:#6CB6FF; font-size:0.78em; letter-spacing:0.1em;">VS CODE</b> &nbsp; **Register `launch/` in `CMakeLists.txt` &amp; deps in `package.xml`** · save with <kbd>Ctrl</kbd> + <kbd>S</kbd>
Open `~/ros2_ws/src/my_robot_bringup/CMakeLists.txt`. Keep the top lines (`cmake_minimum_required`, `project`, compiler flags), optionally delete `if(BUILD_TESTING)...endif()`, and install `launch` right before `ament_package()`:
```cmake
find_package(ament_cmake REQUIRED)

install(DIRECTORY
  launch
  DESTINATION share/${PROJECT_NAME}/
)

ament_package()
```
Open `~/ros2_ws/src/my_robot_bringup/package.xml` and list every package whose nodes you launch under `<buildtool_depend>ament_cmake</buildtool_depend>`:
```xml
  <exec_depend>my_py_pkg</exec_depend>
  <exec_depend>my_cpp_pkg</exec_depend>
```

</div>

<div style="border-left:3px solid #6CB6FF; padding-left:14px; margin:16px 0;">

<b style="color:#FFD166;">03</b> &nbsp;<b style="color:#6CB6FF; font-size:0.78em; letter-spacing:0.1em;">VS CODE</b> &nbsp; **Basic Launch Files (XML, Python &amp; Include)** · save with <kbd>Ctrl</kbd> + <kbd>S</kbd>

**3A. Basic XML (`launch/number_app.launch.xml`)** — same as running `ros2 run <pkg> <exec>` for each node:
```xml
<launch>
    <node pkg="my_py_pkg" exec="number_publisher" />
    <node pkg="my_cpp_pkg" exec="number_counter" />
</launch>
```

**3B. Basic Python (`launch/number_app.launch.py`)** — create with `touch launch/number_app.launch.py` (or New File in VS Code):
```python
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    ld = LaunchDescription()

    number_publisher = Node(
        package="my_py_pkg",
        executable="number_publisher"
    )

    number_counter = Node(
        package="my_cpp_pkg",
        executable="number_counter"
    )

    ld.add_action(number_publisher)
    ld.add_action(number_counter)

    return ld
```

**3C. Bring a Python launch file into XML** — create a **separate** XML file inside `launch/` (e.g., `launch/number_app_from_python.launch.xml`):
```xml
<launch>
    <include file="$(find-pkg-share my_robot_bringup)/launch/number_app.launch.py" />
</launch>
```

</div>

<div style="border-left:3px solid #3DD68C; padding-left:14px; margin:16px 0;">

<b style="color:#FFD166;">04</b> &nbsp;<b style="color:#3DD68C; font-size:0.78em; letter-spacing:0.1em;">TERMINAL</b> &nbsp; **Build, source &amp; launch** *(repeat after adding new files or editing `CMakeLists.txt`)*
```bash
cd ~/ros2_ws                                        # 1. workspace root
colcon build --packages-select my_robot_bringup     # 2. build (add --symlink-install to live-edit existing launch/YAML files)
source install/setup.bash                           # 3. source workspace (or: source ~/.bashrc)

ros2 launch my_robot_bringup number_app.launch.xml  # 4a. run XML launch file
ros2 launch my_robot_bringup number_app.launch.py   # 4b. run Python launch file
```

</div>

<div style="border-left:3px solid #6CB6FF; padding-left:14px; margin:16px 0;">

<b style="color:#FFD166;">05</b> &nbsp;<b style="color:#6CB6FF; font-size:0.78em; letter-spacing:0.1em;">VS CODE</b> &nbsp; **Renaming Nodes &amp; Remapping Topics** · save with <kbd>Ctrl</kbd> + <kbd>S</kbd>, then build–source–run

**XML** — drop `/` from `<node ...>`, add `name="..."`, put `<remap>` inside, and close with `</node>`:
```xml
<launch>
    <node pkg="my_py_pkg" exec="number_publisher" name="my_number_publisher">
        <remap from="/number" to="/my_number" />
    </node>

    <node pkg="my_cpp_pkg" exec="number_counter" name="my_number_counter">
        <remap from="/number" to="/my_number" />
    </node>
</launch>
```

**Python** — add `name` and `remappings` inside `Node(...)`:
```python
    number_counter = Node(
        package="my_cpp_pkg",
        executable="number_counter",
        name="my_number_counter",
        remappings=[("/number", "/my_number")]
    )
```

</div>

<div style="border-left:3px solid #6CB6FF; padding-left:14px; margin:16px 0;">

<b style="color:#FFD166;">06</b> &nbsp;<b style="color:#6CB6FF; font-size:0.78em; letter-spacing:0.1em;">VS CODE</b> &nbsp; **Set Parameters Inline (Quick Method)** · save with <kbd>Ctrl</kbd> + <kbd>S</kbd>, then build–source–run

**XML** — add `<param>` tags inside `<node>...</node>`:
```xml
    <node pkg="my_py_pkg" exec="number_publisher" name="my_number_publisher">
        <remap from="/number" to="/my_number" />
        <param name="number" value="6" />
        <param name="timer_period" value="1.5" />
    </node>
```

**Python** — add `parameters` right under `remappings`:
```python
    number_publisher = Node(
        package="my_py_pkg",
        executable="number_publisher",
        name="my_number_publisher",
        remappings=[("/number", "/my_number")],
        parameters=[
            {"number": 12},
            {"timer_period": 1.3}
        ]
    )
```

</div>

<div style="border-left:3px solid #3DD68C; padding-left:14px; margin:16px 0;">

<b style="color:#FFD166;">7A</b> &nbsp;<b style="color:#3DD68C; font-size:0.78em; letter-spacing:0.1em;">TERMINAL</b> &nbsp; **Package YAML Config: Create `config/` folder** *(replaces loose `~/yaml_params/` files)*
```bash
cd ~/ros2_ws/src/my_robot_bringup                 # 1. go inside bringup package (next to launch/)
mkdir config                                      # 2. create config/ folder
touch config/number_app.yaml                      # 3. create YAML file inside config/
```

</div>

<div style="border-left:3px solid #6CB6FF; padding-left:14px; margin:16px 0;">

<b style="color:#FFD166;">7B</b> &nbsp;<b style="color:#6CB6FF; font-size:0.78em; letter-spacing:0.1em;">VS CODE</b> &nbsp; **Register `config/`, write YAML &amp; load it** · save with <kbd>Ctrl</kbd> + <kbd>S</kbd>, then build–source–run

**1. Update `CMakeLists.txt`** — add `config` next to `launch` with a space (same for any future folder you add):
```cmake
install(DIRECTORY
  launch config
  DESTINATION share/${PROJECT_NAME}/
)
```

**2. Write `config/number_app.yaml`** — top line MUST match `name="..."` in the launch file (2-space indent, double underscore `ros__parameters:`, space after colons):
```yaml
/my_number_publisher:
  ros__parameters:
    number: 6
    timer_period: 1.5
```

**3. Load YAML in XML** — delete or comment out inline `<param>` lines (<kbd>Ctrl</kbd> + <kbd>/</kbd>) and add `<param from=... />`:
```xml
    <node pkg="my_py_pkg" exec="number_publisher" name="my_number_publisher">
        <remap from="/number" to="/my_number" />
        <!-- <param name="number" value="6" />
        <param name="timer_period" value="1.5" /> -->
        <param from="$(find-pkg-share my_robot_bringup)/config/number_app.yaml" />
    </node>
```

**4. Load YAML in Python** — build the package path with `get_package_share_directory` and pass `[param_config]`:
```python
from ament_index_python.packages import get_package_share_directory
import os

# Inside generate_launch_description():
    param_config = os.path.join(
        get_package_share_directory("my_robot_bringup"),
        "config", "number_app.yaml"
    )

    number_publisher = Node(
        package="my_py_pkg",
        executable="number_publisher",
        name="my_number_publisher",
        remappings=[("/number", "/my_number")],
        parameters=[param_config]
    )
```

</div>

<div style="border-left:3px solid #FF6B6B; padding-left:14px; margin:10px 0 20px 0;">

<b style="color:#FF6B6B; font-size:0.8em; letter-spacing:0.08em;">⚠ GOTCHAS</b>
* **Self-closing XML tags:** Plain nodes end with `/>`. Once you nest `<remap>` or `<param>` inside, drop the `/` from the opening `<node ...>` tag and close with `</node>`.
* **Exact name matching:** `$(find-pkg-share ...)` / `get_package_share_directory(...)` must match your exact bringup package name, and `/my_number_publisher:` in YAML must match `name="..."` in your launch file (or use `/**:` for any node).
* **Rebuild after structural edits:** Adding new files (`config/`, new `.launch` or `.yaml` files) or editing `CMakeLists.txt` always requires `colcon build --packages-select my_robot_bringup` + `source install/setup.bash`.

</div>

</details>