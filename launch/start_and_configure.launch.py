from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        # 1. Launch the Turtlesim Node
        Node(
            package='turtlesim',
            executable='turtlesim_node',
            name='turtlesim_manager', # Give it a unique node name
            parameters=[
                # Set the background color parameters (R=0, G=150, B=255)
                {'background_r': 0},
                {'background_g': 150},
                {'background_b': 255}
            ],
            # Remap the topic that turtlesim listens to
            remappings=[
                ('/turtle1/cmd_vel', '/robot_cmd_vel'),
            ]
        ),

        # 2. Launch the Custom Velocity Publisher Node
        Node(
            package='velocity_publisher',
            executable='cmd_vel_pub',
            name='velocity_commander'
        )
    ])
