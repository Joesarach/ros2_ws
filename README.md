<div align="center">

# ROS 2 Workspace & Beginner's Field Handbook

![ROS 2](https://img.shields.io/badge/ROS_2-Jazzy-22314E?style=flat-square&logo=ros&logoColor=white)
![Python](https://img.shields.io/badge/Python-3-3776AB?style=flat-square&logo=python&logoColor=white)
![C++](https://img.shields.io/badge/C++-17-00599C?style=flat-square&logo=cplusplus&logoColor=white)
![Ubuntu](https://img.shields.io/badge/Ubuntu-24.04-E95420?style=flat-square&logo=ubuntu&logoColor=white)

*A hands-on ROS 2 workspace and step-by-step beginner's handbook built while learning ROS 2 from scratch in Python and C++.*

</div>

---

## About This Repo

**ROS 2 (Robot Operating System 2)** is a framework for building robot software out of small, independent programs called **nodes** that communicate with each other—for example, one node reads a sensor, another makes decisions, and a third drives motors.

This repository holds my practice packages alongside a beginner-friendly handbook covering every core building block from creating your first workspace to launching a multi-node application. If you are learning ROS 2 from zero, you can clone the workspace, explore the code, and follow the chapters below in order.

### How to Read This Handbook
Every step is labeled with where you should perform it so you never accidentally paste code into the wrong window:
* **`[Terminal]`** — Run these commands in your Ubuntu terminal (or VS Code's integrated terminal). When two terminals are needed at the same time, they are labeled **`[Terminal 1]`** and **`[Terminal 2]`**.
* **`[VS Code]`** — Edit and save these files in VS Code (or any code editor). Always save with <kbd>Ctrl</kbd> + <kbd>S</kbd> before building.
* `~` is Linux shorthand for your home folder (for example, `/home/your_username`).

---

## Workspace Structure

| Package | Build Type | What's Inside |
| :--- | :--- | :--- |
| `src/my_py_pkg` | `ament_python` | Python nodes: timers, publishers/subscribers, service servers & clients, parameters |
| `src/my_cpp_pkg` | `ament_cmake` | C++ equivalents of the Python nodes using `rclcpp` |
| `src/my_robot_interfaces` | `ament_cmake` | Custom `.msg` and `.srv` interface definitions |
| `src/robot_name_bringup` | `ament_cmake` | XML/Python launch files and YAML parameter configs |

---

## Quick Start

**`[Terminal]`** Clone the repo, build all packages, and load the workspace into your terminal:

```bash
# 1. Clone into your workspace
git clone [https://github.com/Joesarach/ros2_ws.git](https://github.com/Joesarach/ros2_ws.git) ~/ros2_ws
cd ~/ros2_ws

# 2. Build all packages
colcon build --symlink-install

# 3. Source the workspace so ROS 2 can find the packages
source install/setup.bash
```

> [!TIP]
> Add `source ~/ros2_ws/install/setup.bash` to the bottom of your `~/.bashrc` file so every new terminal automatically loads this workspace.

---

## Table of Contents

1. [Chapter 1: Core Workflow and Build Commands](#chapter-1-core-workflow-and-build-commands)
2. [Chapter 2: Creating a Workspace and Package](#chapter-2-creating-a-workspace-and-package)
3. [Chapter 3: Understanding ROS 2 Nodes and Templates](#chapter-3-understanding-ros-2-nodes-and-templates)
4. [Chapter 4: CLI Tools, Remapping, and Turtlesim](#chapter-4-cli-tools-remapping-and-turtlesim)
5. [Chapter 5: Topics (Publishers, Subscribers, and Relays)](#chapter-5-topics-publishers-subscribers-and-relays)
6. [Chapter 6: Services (Request and Response)](#chapter-6-services-request-and-response)
7. [Chapter 7: Custom Interfaces (Messages and Services)](#chapter-7-custom-interfaces-messages-and-services)
8. [Chapter 8: Parameters and YAML Configuration](#chapter-8-parameters-and-yaml-configuration)
9. [Chapter 9: Launch Files and Bringup Packages](#chapter-9-launch-files-and-bringup-packages)

---

## Chapter 1: Core Workflow and Build Commands

<details>
<summary><strong>Click to expand the ROS 2 build cycle, shortcuts & debugging tools</strong></summary>

### The ROS 2 Golden Loop
Almost everything you do in ROS 2 repeats the same 4-step cycle:
1. **Write or edit code** in **`[VS Code]`** inside your workspace's `src/` folder.
2. **Build** with `colcon build` in **`[Terminal]`** — this compiles C++ code and installs Python scripts, configs, and interfaces into the `install/` folder where ROS 2 looks for them.
3. **Source** with `source ~/.bashrc` (or `source install/setup.bash`) in **`[Terminal]`** — this refreshes your current terminal's memory so it sees newly built executables or interfaces.
4. **Run** your node with `ros2 run` or `ros2 launch`.

### `[VS Code & Terminal]` Everyday Shortcuts & Tools

| Action | Shortcut / Command | Where | Notes |
| :--- | :--- | :--- | :--- |
| Comment / uncomment | <kbd>Ctrl</kbd> + <kbd>/</kbd> | VS Code | Toggle comments on selected lines |
| Save file | <kbd>Ctrl</kbd> + <kbd>S</kbd> | VS Code | Always save before building or running |
| Go up 2 folders | `cd ../..` | Terminal | Quick directory navigation |
| Live Python edits | `--symlink-install` | Terminal | Lets Python edits apply immediately without rebuilding (still rebuild after adding new files, editing `setup.py`, or editing `.msg`/`.srv` files) |
| Visualize live graph | `rqt` or `rqt_graph` | Terminal | Opens a live visual diagram showing all running nodes and how they connect |

### `[Terminal]` Essential Build Commands

```bash
cd ~/ros2_ws                                               # 1. go to workspace root
colcon build                                               # build every package in src/
colcon build --packages-select my_py_pkg                   # build only one specific package (faster)
colcon build --packages-select my_py_pkg --symlink-install # build + link Python files for live edits
source ~/.bashrc                                           # 2. reload current terminal environment
```

> [!WARNING]
> **ALWAYS** run `colcon build` from your workspace root (`~/ros2_ws`), **NEVER** from inside `src/`. Building inside `src/` creates misplaced `build/`, `install/`, and `log/` folders that will break future builds.

</details>

---

## Chapter 2: Creating a Workspace and Package

<details>
<summary><strong>Click to expand how workspaces & packages work and how to create one</strong></summary>

### What Is a Workspace vs. a Package?
* **Workspace (e.g., `~/ros2_ws`):** The outer project folder. Your source code always lives inside its `src/` subfolder, while `colcon build` automatically generates `build/`, `install/`, and `log/` alongside `src/`.
* **Package (e.g., `my_py_pkg`):** A self-contained subfolder inside `src/` holding related code, dependencies (`package.xml`), and build instructions (`setup.py` for Python or `CMakeLists.txt` for C++).
* **Build types:** Use `--build-type ament_python` for Python packages. C++ packages (and special interface/launch packages) use `ament_cmake`, which is ROS 2's automatic default.

### `[Terminal]` Create a New Workspace & Python Package (Step-by-Step)

```bash
# 1. Create the workspace and its src/ folder (-p creates parent folders automatically)
mkdir -p ~/my_ws/src
cd ~/my_ws/src

# 2. Create a Python package with common ROS 2 dependencies pre-wired
ros2 pkg create my_pkg_name --build-type ament_python --dependencies rclpy example_interfaces

# 3. Create a .gitignore in workspace root (keeps generated build files & huge VS Code caches off GitHub)
printf "build/\ninstall/\nlog/\n.vscode/\n*.vc.db\n__pycache__/\n*.pyc\n" > ~/my_ws/.gitignore

# 4. Return to workspace root and run the initial build
cd ~/my_ws
colcon build --symlink-install

# 5. Auto-source this workspace in every future terminal
#    (Use local_setup.bash if you have multiple workspaces alongside ~/ros2_ws)
echo "source ~/my_ws/install/local_setup.bash" >> ~/.bashrc

# 6. Apply ~/.bashrc in your current terminal right now
source ~/.bashrc
```

> [!TIP]
> **Optional Troubleshooting — Made a typo when adding a workspace to `~/.bashrc`?**
> You do **not** need this if Step 5 worked cleanly. If you accidentally appended a wrong folder name, run these two commands in **`[Terminal]`** to delete the bad line and reload:
> ```bash
> sed -i '/wrong_ws_name/d' ~/.bashrc
> source ~/.bashrc
> ```

</details>

---

## Chapter 3: Understanding ROS 2 Nodes and Templates

<details>
<summary><strong>Click to expand what a node is, how the Python template works & Python/C++ boilerplates</strong></summary>

### What Is a Node?
A **node** is a single-purpose mini-program inside your robot system. Instead of cramming an entire robot into one giant 5,000-line file, ROS 2 splits responsibilities into small nodes (one reads a temperature sensor, one controls a motor, one logs errors). If one node crashes, you can restart or debug it independently.

### Why Use an OOP (Class) Template?
Every node below inherits from ROS 2's built-in `Node` class (`class MyCustomNode(Node):`). That gives you two big benefits right away:
1. Your node automatically inherits ROS 2's built-in tools (`create_timer`, `create_publisher`, `create_subscription`, `create_service`, `get_logger`, etc.).
2. Anything stored on `self.` (like `self.counter_`) acts as the node's shared memory across all its timers and callbacks.

### How the Python Template Actually Runs (4-Part Mental Model)
Rather than memorizing 19 lines of code, think of every Python ROS 2 node as four small blocks:
1. **Toolbox (top 3 lines):** Tell Ubuntu to use Python 3 and import `rclpy` (ROS 2's Python library) and the `Node` blueprint.
2. **Blueprint (`class MyCustomNode`):** Define what your node will do when built. Nothing actually starts running here yet.
3. **Power Switch (`def main`):** Turn ROS 2 on (`init`), build one live copy of your node (which runs `__init__`), keep it awake waiting for events (`spin`), and shut it down cleanly when you press <kbd>Ctrl</kbd> + <kbd>C</kbd> (`shutdown`).
4. **Start Button (`if __name__ == "__main__":`):** Calls `main()` when the file is executed.

| Line | Plain-English Meaning |
| :--- | :--- |
| `#!/usr/bin/env python3` | Tells Linux to run this file using Python 3 |
| `import rclpy` | Loads the ROS 2 Python client library |
| `from rclpy.node import Node` | Imports ROS 2's base `Node` class |
| `class MyCustomNode(Node):` | Creates your custom node blueprint inheriting `Node` features |
| `def __init__(self):` | Runs once when the node starts (set up timers, topics, services here) |
| `super().__init__("node_name")` | Registers your node's official name on the ROS 2 network |
| `rclpy.init(args=args)` | Powers ROS 2 communications ON |
| `node = MyCustomNode()` | Instantiates your node (triggers `__init__`) |
| `rclpy.spin(node)` | Keeps the node alive and listening for timers/messages until <kbd>Ctrl</kbd> + <kbd>C</kbd> |
| `rclpy.shutdown()` | Powers ROS 2 communications OFF cleanly |

### `[VS Code]` Python OOP Node Template (`template_python_node.py`)
Copy this starter skeleton whenever you create a new Python node, and rename the lines marked `# MODIFY NAME`:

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

### `[VS Code]` C++ OOP Node Template (`template_cpp_node.cpp`)
C++ follows the exact same 4-part structure using `rclcpp` (ROS 2's C++ library) instead of `rclpy`:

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

</details>

---

## Chapter 4: CLI Tools, Remapping, and Turtlesim

<details>
<summary><strong>Click to expand runtime renaming, topic remapping & Turtlesim practice commands</strong></summary>

### What Is Runtime Remapping?
Two nodes running at the same time should not share the exact same name, and sometimes you want to connect a publisher and subscriber that use different default topic names. **Remapping** lets you rename a node (`__node:=`) or reroute a topic (`old_topic:=new_topic`) directly from the terminal using `--ros-args -r` — **without editing a single line of code**.

### `[Terminal]` Rename Nodes & Remap Topics at Runtime

```bash
# Rename a node at startup without changing its source code
ros2 run my_py_pkg py_node --ros-args -r __node:=abc

# Run a publisher and subscriber with custom names connected over a remapped topic
# (Run each command in its own terminal; both must remap to the exact same new topic name)
ros2 run my_py_pkg robot_news_station --ros-args -r __node:=my_station -r robot_news:=my_news
ros2 run my_py_pkg smartphone --ros-args -r __node:=smartphone3 -r robot_news:=my_news
```

### What Is Turtlesim?
**Turtlesim** is a tiny built-in 2D turtle simulator that comes pre-installed with ROS 2. It gives you a safe sandbox to practice topics, services, parameters, and CLI debugging without needing physical hardware.

### `[Terminal]` Turtlesim Quick Test

**`[Terminal 1]`** Start the turtle window:
```bash
ros2 run turtlesim turtlesim_node
```

**`[Terminal 2]`** Drive the turtle with your keyboard arrow keys **OR** publish velocity commands directly from the CLI:
```bash
# Option A: Drive interactively with arrow keys
ros2 run turtlesim turtle_teleop_key

# Option B: Publish velocity commands at 2 Hz directly from the terminal
ros2 topic pub -r 2 /turtle1/cmd_vel geometry_msgs/msg/Twist "{linear: {x: 1.0}, angular: {z: 1.0}}"
```

</details>

---

## Chapter 5: Topics (Publishers, Subscribers, and Relays)

<details>
<summary><strong>Click to expand how Topics work, code patterns & debugging commands</strong></summary>

### What Is a Topic?
A **Topic** is a named, **one-way data stream**—think of it like a radio frequency.
* A **Publisher** broadcasts messages onto a topic (usually on a repeating timer) without knowing or caring who is listening.
* A **Subscriber** tunes into a topic and automatically triggers a callback function every time a new message arrives.
* **Two rules to connect:** Both nodes must use the **exact same topic name** and the **exact same message data type**.
* **What does `10` mean?** The `10` passed to `create_publisher` / `create_subscription` is the **queue size**—if messages arrive faster than a node can process them, ROS 2 buffers up to 10 messages before dropping the oldest ones.

---

### Step 1 — `[Terminal]` Create a New Python Node File & Inspect the Message
*(Use this same setup every time you add a new Python node.)*

```bash
cd ~/ros2_ws/src/my_py_pkg/my_py_pkg                       # 1. go to the inner folder holding .py nodes
ls                                                         # 2. see existing node files
touch node_name.py                                         # 3. create a blank Python file
chmod +x node_name.py                                      # 4. mark the file executable (+x)
ros2 interface show example_interfaces/msg/Int64           # 5. inspect the message's field names (e.g., data)
code ~/ros2_ws                                             # 6. open workspace root in VS Code
```

### Step 2 — `[VS Code]` Set Up the Node File
1. Open `src/my_py_pkg/my_py_pkg/node_name.py` and paste the **Python OOP Node Template** from Chapter 3.
2. Rename the class and node name (lines marked `# MODIFY NAME`).
3. Confirm `<depend>example_interfaces</depend>` exists in `src/my_py_pkg/package.xml`.
4. Add the message import at the top of `node_name.py`:

```python
from example_interfaces.msg import Int64
```

### Step 3 — `[VS Code]` Add Your Topic Logic (Pick One Pattern)

#### Pattern 3A: Publisher (Broadcasts on a Timer)
Use this when a node generates data on a schedule (e.g., reading a sensor every second).

Inside `__init__` (8 spaces):
```python
        self.number_ = 2
        self.number_publisher_ = self.create_publisher(Int64, "number", 10)
        self.number_timer_ = self.create_timer(1.0, self.publish_number)
        self.get_logger().info("Number publisher has been started.")
```

Callback inside the class (4 spaces, aligned with `def __init__`):
```python
    def publish_number(self):
        msg = Int64()
        msg.data = self.number_
        self.number_publisher_.publish(msg)
```

#### Pattern 3B: Subscriber Only (Reacts to Incoming Messages — No Timer Needed)
Use this when a node only needs to react whenever new data arrives.

Inside `__init__` (8 spaces):
```python
        self.subscriber_ = self.create_subscription(
            Int64, "topic_name", self.callback_topic_name, 10)
        self.get_logger().info("Node has been started.")
```

Callback inside the class (4 spaces):
```python
    def callback_topic_name(self, msg: Int64):
        self.get_logger().info(str(msg.data))
```

#### Pattern 3C: Subscriber + Publisher Relay (Process & Forward)
Use this when a node listens to an input topic, updates internal state or transforms the data, and immediately publishes the result to an output topic (like `number_counter`).

Inside `__init__` (8 spaces):
```python
        self.counter_ = 0
        self.publisher_ = self.create_publisher(Int64, "out_topic", 10)
        self.subscriber_ = self.create_subscription(
            Int64, "in_topic", self.callback_in_topic, 10)
```

Callback inside the class (4 spaces):
```python
    def callback_in_topic(self, msg: Int64):
        self.counter_ += msg.data
        new_msg = Int64()
        new_msg.data = self.counter_
        self.publisher_.publish(new_msg)
```

### Step 4 — Register, Build, Source & Run

**`[VS Code]`** Open `~/ros2_ws/src/my_py_pkg/setup.py` and register the executable under `'console_scripts'` (this maps the terminal command name to your file's `main` function), then save (<kbd>Ctrl</kbd> + <kbd>S</kbd>):

```python
"node_name = my_py_pkg.node_name:main",
```

**`[Terminal 1]`** Build from workspace root, reload, and run:

```bash
cd ~/ros2_ws                                               # 1. workspace root
colcon build --packages-select my_py_pkg --symlink-install # 2. build package
source ~/.bashrc                                           # 3. reload terminal
ros2 run my_py_pkg node_name                               # 4. start the node
```

### Step 5 — `[Terminal 2]` Inspect & Debug Live Topics
*(Open a second terminal while your nodes are running.)*

```bash
ros2 node list                                             # list all running nodes
ros2 topic list                                            # list all active topics
ros2 topic echo /topic_name                                # print live messages flowing through a topic
ros2 topic info /topic_name                                # show message type + publisher/subscriber count
ros2 topic hz /topic_name                                  # measure publishing frequency (Hz)
rqt_graph                                                  # open a visual graph of nodes & topics

# Test a subscriber without running a publisher by faking messages at 1 Hz:
ros2 topic pub -r 1 /topic_name example_interfaces/msg/Int64 "{data: 2}"
```

</details>

---

## Chapter 6: Services (Request and Response)

<details>
<summary><strong>Click to expand when to use Services, Server code & CLI discovery</strong></summary>

### What Is a Service (and When to Use It vs. a Topic)?
Ask yourself: *"Am I continuously broadcasting data, or do I want to trigger an action and get a reply back?"*
* **Topic:** Continuous, one-way stream (e.g., live temperature readings).
* **Service:** On-demand, **two-way Request/Response** call (e.g., *"add 3 + 7"* → *"10"*, or *"reset the counter"* → *"done"*).
* A **Service Server** waits for incoming requests, does the work, and sends back a response. Only **one** server can host a given service name, while **many** clients can call it.

---

### Step 1 — `[Terminal]` Inspect the Service Interface & Create the Server File
Every `.srv` interface has two sections split by `---`: **Request** fields sit above `---`, and **Response** fields sit below `---`.

```bash
ros2 interface show example_interfaces/srv/AddTwoInts      # 1. inspect Request (above ---) & Response (below ---)
cd ~/ros2_ws/src/my_py_pkg/my_py_pkg                       # 2. inner Python nodes folder
touch add_two_ints_server.py                               # 3. create empty server file
chmod +x add_two_ints_server.py                            # 4. make executable (+x)
code ~/ros2_ws                                             # 5. open workspace root in VS Code
```

### Step 2 — `[VS Code]` Write the Service Server
Open `add_two_ints_server.py`, paste the **Python OOP Node Template**, confirm `example_interfaces` is in `package.xml`, and rename the class/node to `AddTwoIntsServerNode` / `"add_two_ints_server"`.

Top import:
```python
from example_interfaces.srv import AddTwoInts
```

Inside `__init__` (8 spaces — note that services do **not** take a queue size `10`):
```python
        self.server_ = self.create_service(
            AddTwoInts, "add_two_ints", self.callback_add_two_ints)
        self.get_logger().info("Add Two Ints server has been started.")
```

Callback inside class (4 spaces — **must** end with `return response` or the caller will hang forever):
```python
    def callback_add_two_ints(self, request: AddTwoInts.Request, response: AddTwoInts.Response):
        response.sum = request.a + request.b
        self.get_logger().info(str(request.a) + " + " +
                               str(request.b) + " = " + str(response.sum))
        return response
```

Save with <kbd>Ctrl</kbd> + <kbd>S</kbd>.

### Step 3 — Register, Build, Run & Call

**`[VS Code]`** Open `~/ros2_ws/src/my_py_pkg/setup.py`, add under `'console_scripts'`, and save (<kbd>Ctrl</kbd> + <kbd>S</kbd>):
```python
"add_two_ints_server = my_py_pkg.add_two_ints_server:main",
```

**`[Terminal 1]`** Build, reload, and start the server:
```bash
cd ~/ros2_ws                                               # 1. workspace root
colcon build --packages-select my_py_pkg --symlink-install # 2. build package
source ~/.bashrc                                           # 3. reload terminal
ros2 run my_py_pkg add_two_ints_server                     # 4. start service server
```

**`[Terminal 2]`** Call your running service from another terminal:
```bash
ros2 service call /add_two_ints example_interfaces/srv/AddTwoInts "{a: 3, b: 7}"
```

### Bonus — `[Terminal]` Discover & Call Any Unknown Service (Without Reading Code)
Whenever you run an unfamiliar node (like Turtlesim or a third-party driver), use this 4-command workflow to inspect and call its services:

```bash
ros2 service list                                          # 1. list all active services
ros2 service type /service_name                            # 2. find the service's interface type
ros2 interface show <interface_path>                       # 3. view required Request fields (above ---)
ros2 service call /service_name <interface_path> "{...}"   # 4. call the service with YAML request data
```

</details>

---

## Chapter 7: Custom Interfaces (Messages and Services)

<details>
<summary><strong>Click to expand what Interfaces are and how to build custom .msg & .srv files</strong></summary>

### What Is a Custom Interface (and Why Build One)?
An **Interface** is simply a "blank form" (a short text file) that defines what data fields travel over a Topic (`.msg`) or Service (`.srv`).
* **Use built-in interfaces first:** ROS 2 already ships with `common_interfaces` (like `geometry_msgs`, `sensor_msgs`, `std_msgs`) that standard tools like RViz and Nav2 expect.
* **Create custom interfaces for your own robot's specific data:** If your robot needs to send a bundled packet—such as temperature + motor readiness + a debug string together—creating a dedicated `*_interfaces` package keeps your data clean instead of juggling three separate topics.

> [!IMPORTANT]
> Custom interface packages **must** use the default `ament_cmake` build type (do **not** pass `--build-type ament_python`). Even if you only write Python nodes, ROS 2 uses CMake as the code generator that compiles your `.msg`/`.srv` text files into importable Python and C++ modules.

---

### Step 1 — `[Terminal]` Create & Clean the Dedicated Interface Package

```bash
cd ~/ros2_ws/src                       # 1. go to src/ folder
ros2 pkg create my_robot_interfaces    # 2. create package (ament_cmake is the automatic default)
cd ~/ros2_ws/src/my_robot_interfaces   # 3. enter the new package
ls                                     # 4. view generated folders
rm -rf include/ src/                   # 5. delete unused C++ folders (-r recursive, -f force)
mkdir msg srv                          # 6. create msg/ and srv/ folders for your definitions
```

### Step 2 — `[Terminal]` Create Empty `.msg` and `.srv` Files
*(Or right-click `msg/` or `srv/` in **`[VS Code]`** → **New File**.)*

**Strict Naming Rules (the build fails if broken):**

| Rule | Format | Example |
| :--- | :--- | :--- |
| Filename | `PascalCase` (capitalized, **no** underscores) | `HardwareStatus.msg` |
| Field name | `snake_case` (all lowercase, underscores OK) | `are_motors_ready` |
| Common types | `bool`, `int64`, `float64`, `string`, `int64[]` (array) | `float64 temperature` |

```bash
cd ~/ros2_ws/src/my_robot_interfaces   # 1. package root
touch msg/HardwareStatus.msg           # 2. create empty .msg file
touch srv/ComputeRectangleArea.srv     # 3. create empty .srv file
code ~/ros2_ws                         # 4. open workspace root in VS Code
```

### Step 3 — `[VS Code]` Define Your Fields
Open `src/my_robot_interfaces/msg/HardwareStatus.msg` *(for Topics — one-way)* and save (<kbd>Ctrl</kbd> + <kbd>S</kbd>):

```text
float64 temperature
bool are_motors_ready
string debug_message
```

Open `src/my_robot_interfaces/srv/ComputeRectangleArea.srv` *(for Services — Request above `---`, Response below `---`)* and save (<kbd>Ctrl</kbd> + <kbd>S</kbd>):

```text
float64 length
float64 width
---
float64 area
```

### Step 4 — `[VS Code]` Enable Interface Generation in `package.xml`
Open `src/my_robot_interfaces/package.xml` and add these 3 lines right below `<buildtool_depend>ament_cmake</buildtool_depend>` (they tell ROS 2 to generate Python/C++ interface code for this package), then save (<kbd>Ctrl</kbd> + <kbd>S</kbd>):

```xml
  <buildtool_depend>rosidl_default_generators</buildtool_depend>
  <exec_depend>rosidl_default_runtime</exec_depend>
  <member_of_group>rosidl_interface_packages</member_of_group>
```

### Step 5 — `[VS Code]` Register Every File in `CMakeLists.txt`
Open `src/my_robot_interfaces/CMakeLists.txt`. Keep the top lines (`cmake_minimum_required`, `project`, compiler flags) untouched, optionally delete the `if(BUILD_TESTING)...endif()` block, list **every** `.msg` and `.srv` file inside `rosidl_generate_interfaces`, and save (<kbd>Ctrl</kbd> + <kbd>S</kbd>):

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

> [!TIP]
> **Using types from another package (e.g., `geometry_msgs`) inside your custom `.msg`?**
> Add `<depend>geometry_msgs</depend>` in `package.xml`, `find_package(geometry_msgs REQUIRED)` in `CMakeLists.txt`, and `DEPENDENCIES geometry_msgs` inside `rosidl_generate_interfaces(...)`.

### Step 6 — `[Terminal]` Build, Source & Verify

```bash
cd ~/ros2_ws                                        # 1. workspace root
colcon build --packages-select my_robot_interfaces  # 2. compile interfaces into Python/C++ modules
source ~/.bashrc                                    # 3. reload terminal so ROS 2 sees the new interfaces

# 4–6. Verify ROS 2 recognizes your custom interfaces:
ros2 interface show my_robot_interfaces/msg/HardwareStatus
ros2 interface show my_robot_interfaces/srv/ComputeRectangleArea
ros2 interface package my_robot_interfaces
```

> [!WARNING]
> Always build from `~/ros2_ws` and **re-run `colcon build` + `source ~/.bashrc` after every `.msg` or `.srv` edit** — `--symlink-install` does not auto-update compiled interfaces.

### Step 7 — Use Your Custom Interface Inside a Python Node (`my_py_pkg`)

1. **`[VS Code]`** Open `src/my_py_pkg/package.xml` and declare the dependency:
```xml
  <depend>my_robot_interfaces</depend>
```

2. **`[Terminal]`** Create the new Python node file:
```bash
cd ~/ros2_ws/src/my_py_pkg/my_py_pkg    # 1. inner Python nodes folder
touch hardware_status_publisher.py       # 2. create empty node
chmod +x hardware_status_publisher.py    # 3. make executable (+x)
```

3. **`[VS Code]`** Import and use the custom interface inside `hardware_status_publisher.py` (exact same pattern as built-in interfaces):
```python
from my_robot_interfaces.msg import HardwareStatus
from my_robot_interfaces.srv import ComputeRectangleArea

msg = HardwareStatus()
msg.temperature = 43.7            # Must be a float (e.g. 43.0, not integer 43)
msg.are_motors_ready = True
msg.debug_message = "Nothing special"
self.hw_status_pub_.publish(msg)
```

4. **`[VS Code]`** Register the executable in `src/my_py_pkg/setup.py` under `'console_scripts'` and save (<kbd>Ctrl</kbd> + <kbd>S</kbd>):
```python
"hw_status_publisher = my_py_pkg.hardware_status_publisher:main",
```

5. **`[Terminal]`** Rebuild `my_py_pkg`, source, and run:
```bash
cd ~/ros2_ws                                               # 1. workspace root
colcon build --packages-select my_py_pkg --symlink-install # 2. build Python pkg
source ~/.bashrc                                           # 3. reload terminal
ros2 run my_py_pkg hw_status_publisher                     # 4. run the node
```

</details>

---

## Chapter 8: Parameters and YAML Configuration

<details>
<summary><strong>Click to expand declaring parameters, CLI overrides & YAML config files</strong></summary>

### What Are Parameters?
**Parameters** are configurable settings stored inside a node (like speed limits, publishing rates, or sensor IDs). Instead of hardcoding values and editing your code every time a setting changes, you declare parameters with defaults and override them from the terminal or a YAML config file at startup.

---

### Step 1 — `[VS Code]` Declare & Read Parameters in a Python Node
Always declare parameters inside `__init__` (8 spaces) with a **default value** — ROS 2 locks each parameter's data type from that default (`int`, `float`, `str`, `bool`, or arrays like `[0, 0, 0]`).

Example (`src/my_py_pkg/my_py_pkg/number_publisher.py`), then save (<kbd>Ctrl</kbd> + <kbd>S</kbd>):

```python
        # 1. Declare with default values (locks the data type!)
        self.declare_parameter("number", 2)
        self.declare_parameter("timer_period", 1.0)

        # 2. Read values into node memory (.value is required!)
        self.number_ = self.get_parameter("number").value
        self.timer_period_ = self.get_parameter("timer_period").value
```

### Step 2 — `[Terminal 1]` Pass Parameters at Startup (`-p`)
Use `--ros-args` followed by `-p param_name:=value`. The value's type **must** match the declared default (for example, `1.0` for a float, not `1`):

```bash
# Override one or more parameters on your node
ros2 run my_py_pkg number_publisher --ros-args -p number:=3 -p timer_period:=0.5

# Turtlesim example: remove blue from the background color
ros2 run turtlesim turtlesim_node --ros-args -p background_b:=0
```

### Step 3 — `[Terminal 2]` Inspect or Modify Parameters on a Running Node
*(Run in a second terminal while the node is active.)*

```bash
ros2 param list                                 # 1. list all active nodes & their parameter names
ros2 param get /turtlesim background_b          # 2. read a param (needs BOTH /node_name and param_name)
ros2 param set /turtlesim background_b 0        # 3. change a parameter live while the node runs
ros2 param dump /turtlesim                      # 4. print current params in ready-to-save YAML format
```

### Step 4 — Save Parameters in a Reusable YAML File
Typing `-p` flags gets messy when a node has many settings or when you run multiple copies of the same node. A **YAML file** stores all those settings neatly in one place.

**`[Terminal]`** Create a folder and empty YAML file (you can store it anywhere; Chapter 9 shows how to move it cleanly inside a bringup package):
```bash
mkdir -p ~/yaml_params                          # 1. create folder (-p avoids error if it already exists)
cd ~/yaml_params                                # 2. move into folder
touch number_params.yaml                        # 3. create empty YAML file
code number_params.yaml                         # 4. open in VS Code (or use: gedit number_params.yaml)
```

**`[VS Code]`** Define parameters for one or more nodes and save (<kbd>Ctrl</kbd> + <kbd>S</kbd>):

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

> [!IMPORTANT]
> **Strict YAML Rules (breaking any of these causes silent failures or crashes):**
> * Use **2-space indentation** — never tabs.
> * `ros__parameters:` must have a **double underscore** (`__`) and a trailing colon (`:`).
> * Always put a **space after every colon** (`number: 5`, **not** `number:5`).
> * The top header (`/number_publisher1:`) must exactly match the node's name from `ros2 node list` (or use `/**:` to apply to *any* node).

### Step 5 — `[Terminal]` Load a YAML File at Runtime (`--params-file`)

```bash
# Load YAML for a node whose default name appears in the file
ros2 run my_py_pkg number_publisher --ros-args --params-file ~/yaml_params/number_params.yaml

# Rename the node (-r __node:=...) to pick a specific block from the YAML file (run in separate terminals)
ros2 run my_py_pkg number_publisher --ros-args -r __node:=number_publisher1 --params-file ~/yaml_params/number_params.yaml
ros2 run my_py_pkg number_publisher --ros-args -r __node:=number_publisher2 --params-file ~/yaml_params/number_params.yaml
```

</details>

---

## Chapter 9: Launch Files and Bringup Packages

<details>
<summary><strong>Click to expand bringup packages, XML/Python launch files & packaged YAML configs</strong></summary>

### What Are Launch Files and Bringup Packages?
As your robot grows, opening 5 separate terminals and typing long `ros2 run` commands with remappings and parameter flags becomes tedious and error-prone. A **Launch File** starts your entire system—nodes across multiple packages, custom node names, topic remappings, and YAML configs—in **one single command**.

By convention, launch files and YAML configs live together inside a dedicated **bringup package** named `<your_robot>_bringup`. *(The commands below use `my_robot_bringup` as an example; swap it for your own package name, such as `robot_name_bringup` in this repo.)*

ROS 2 supports two common launch file formats:
* **XML (`.launch.xml`):** Short, clean, and easy to read for standard startups.
* **Python (`.launch.py`):** More verbose, but ideal when you need loops, `if` conditions, or dynamic file paths.

---

### Step 1 — `[Terminal]` Create & Clean the Bringup Package

```bash
cd ~/ros2_ws/src                                  # 1. go to src/ folder
ros2 pkg create my_robot_bringup                  # 2. create package (ament_cmake is the automatic default)
cd ~/ros2_ws/src/my_robot_bringup                 # 3. move into the new package
ls                                                # 4. inspect default folders
rm -rf include/ src/                              # 5. remove unused C++ folders
mkdir launch                                      # 6. create launch/ folder
touch launch/number_app.launch.xml                # 7. create an empty XML launch file (or .launch.py)
code ~/ros2_ws                                    # 8. open workspace root in VS Code
```

### Step 2 — `[VS Code]` Register `launch/` in `CMakeLists.txt` & Dependencies in `package.xml`
ROS 2 won't see your launch files until `CMakeLists.txt` tells `colcon` to copy the `launch/` folder into `install/share/`.

1. Open `src/my_robot_bringup/CMakeLists.txt`. Keep the top boilerplate (`cmake_minimum_required`, `project`, compiler flags), optionally delete `if(BUILD_TESTING)...endif()`, and install `launch` right before `ament_package()`:
```cmake
find_package(ament_cmake REQUIRED)

install(DIRECTORY
  launch
  DESTINATION share/${PROJECT_NAME}/
)

ament_package()
```

2. Open `src/my_robot_bringup/package.xml` and list every package whose nodes this bringup package launches under `<buildtool_depend>ament_cmake</buildtool_depend>`:
```xml
  <exec_depend>my_py_pkg</exec_depend>
  <exec_depend>my_cpp_pkg</exec_depend>
```

Save both files (<kbd>Ctrl</kbd> + <kbd>S</kbd>).

### Step 3 — `[VS Code]` Write a Basic Launch File (XML or Python)

#### Option 3A: Basic XML (`launch/number_app.launch.xml`)
Each `<node>` line is equivalent to running `ros2 run <pkg> <exec>`:
```xml
<launch>
    <node pkg="my_py_pkg" exec="number_publisher" />
    <node pkg="my_cpp_pkg" exec="number_counter" />
</launch>
```

#### Option 3B: Basic Python (`launch/number_app.launch.py`)
*(Create the file first with `touch launch/number_app.launch.py` in Terminal, or New File in VS Code.)*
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

> [!TIP]
> **Optional — Including one launch file inside another:**
> You can trigger a Python launch file from a **separate** XML launch file (e.g., `launch/number_app_from_python.launch.xml`) using `<include>`:
> ```xml
> <launch>
>     <include file="$(find-pkg-share my_robot_bringup)/launch/number_app.launch.py" />
> </launch>
> ```

### Step 4 — `[Terminal]` Build, Source & Launch
*(Repeat this whenever you add new files or edit `CMakeLists.txt`.)*

```bash
cd ~/ros2_ws                                        # 1. workspace root
colcon build --packages-select my_robot_bringup     # 2. build (add --symlink-install to live-edit existing launch/YAML files)
source install/setup.bash                           # 3. source workspace (or: source ~/.bashrc)

ros2 launch my_robot_bringup number_app.launch.xml  # 4a. run XML launch file
ros2 launch my_robot_bringup number_app.launch.py   # 4b. run Python launch file
```

---

### Step 5 — `[VS Code]` Renaming Nodes & Remapping Topics in a Launch File
*(Save with <kbd>Ctrl</kbd> + <kbd>S</kbd>, then rebuild, source, and relaunch.)*

**XML** — remove `/` from the opening `<node ...>` tag, add `name="..."`, nest `<remap>` inside, and close with `</node>`:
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

---

### Step 6 — `[VS Code]` Setting Parameters Inline (Quick Method)
Best when you only need to tweak 1 or 2 parameters. *(Save, then rebuild–source–relaunch.)*

**XML** — add `<param>` tags inside `<node>...</node>`:
```xml
    <node pkg="my_py_pkg" exec="number_publisher" name="my_number_publisher">
        <remap from="/number" to="/my_number" />
        <param name="number" value="6" />
        <param name="timer_period" value="1.5" />
    </node>
```

**Python** — add `parameters` directly below `remappings`:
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

---

### Step 7 — Packaging YAML Configs Inside Your Bringup Package (`config/`)
Instead of keeping loose YAML files in `~/yaml_params/`, storing them in `my_robot_bringup/config/` keeps your entire robot configuration portable and version-controlled in Git.

#### 7A — `[Terminal]` Create the `config/` Folder & YAML File
```bash
cd ~/ros2_ws/src/my_robot_bringup                 # 1. go inside bringup package (next to launch/)
mkdir config                                      # 2. create config/ folder
touch config/number_app.yaml                      # 3. create YAML file inside config/
```

#### 7B — `[VS Code]` Register `config/`, Write YAML & Load It

1. **Update `src/my_robot_bringup/CMakeLists.txt`** — add `config` next to `launch` separated by a space (do the same for any future folder you add):
```cmake
install(DIRECTORY
  launch config
  DESTINATION share/${PROJECT_NAME}/
)
```

2. **Write `src/my_robot_bringup/config/number_app.yaml`** — the top line **must** match the `name="..."` assigned in your launch file (2-space indent, double underscore `ros__parameters:`, space after colons):
```yaml
/my_number_publisher:
  ros__parameters:
    number: 6
    timer_period: 1.5
```

3. **Load the YAML file in XML** — delete or comment out inline `<param>` lines (<kbd>Ctrl</kbd> + <kbd>/</kbd>) and point `<param from=... />` to your config file:
```xml
    <node pkg="my_py_pkg" exec="number_publisher" name="my_number_publisher">
        <remap from="/number" to="/my_number" />
        <!-- <param name="number" value="6" />
        <param name="timer_period" value="1.5" /> -->
        <param from="$(find-pkg-share my_robot_bringup)/config/number_app.yaml" />
    </node>
```

4. **Load the YAML file in Python** — locate the installed package path with `get_package_share_directory` and pass `[param_config]`:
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

5. **`[Terminal]`** Save all files (<kbd>Ctrl</kbd> + <kbd>S</kbd>), then rebuild `my_robot_bringup`, source, and launch (Step 4).

> [!WARNING]
> **Common Launch File Gotchas**
> * **Self-closing XML tags:** Simple nodes end with `/>`. As soon as you nest `<remap>` or `<param>` inside, drop the `/` from the opening `<node ...>` tag and close with `</node>`.
> * **Exact name matching:** `$(find-pkg-share ...)` / `get_package_share_directory(...)` must match your exact bringup package name, and `/my_number_publisher:` in YAML must match `name="..."` in your launch file (or use `/**:` to match any node).
> * **Rebuild after structural edits:** Adding new files (`config/`, new `.launch` or `.yaml` files) or editing `CMakeLists.txt` always requires `colcon build --packages-select my_robot_bringup` + `source install/setup.bash`.

</details>

---

<div align="center">
  <sub><a href="#table-of-contents">Back to Table of Contents ↑</a></sub>
</div>
