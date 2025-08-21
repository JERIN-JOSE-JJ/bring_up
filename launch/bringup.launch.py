from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package="robot_gui",
            executable="robot_gui_main",
            name="robot_gui",
            output='screen'
        ),

        Node(
            package="autonomous_control",
            executable="autonomous_controller_node",
            name="autonomous_control",
            output='screen'
        ),

        Node(
            package="motor_control_pkg",
            executable="motor_serial_node",
            name="motor_control",
            output='screen'
        ),

        Node(
            package="motor_control_pkg",
            executable="fake_odom_node",
            name="fake_odom",
            output='screen'
            
        ),

        Node(
            package="multiplexer",
            executable="cmd_vel_mux_node",
            name="mux",
            output='screen'
        ),

        

        Node(
            package="sllidar_ros2",
            executable="sllidar_node",
            name="sllidar_node",
            output='screen',
            parameters=[{'serial_port':'/dev/ttyUSB0'}]
        )

    ])