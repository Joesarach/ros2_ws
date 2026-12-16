cmake_minimum_required(VERSION 3.8)
project(my_cpp_pkg)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

# find dependencies
find_package(ament_cmake REQUIRED)
find_package(rclcpp REQUIRED)

add_executable(cpp_node src/my_first_node.cpp) #create an executable named cpp_node from the source file my_first_node.cpp
ament_target_dependencies(cpp_node rclcpp) #specify the dependencies for the executable

install(TARGETS
  cpp_node #executable name
  DESTINATION lib/${PROJECT_NAME}) #specifies the installation directory for the executable

ament_package()
