import sys
from pathlib import Path

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.actions import IncludeLaunchDescription
from launch.conditions import IfCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from robotnik_common.launch import ConfigFile

sys.path.append(str(Path(__file__).resolve().parent))

from rbkairos_moveit_launch_utils import declare_frame_prefix_arg
from rbkairos_moveit_launch_utils import get_config_path
from rbkairos_moveit_launch_utils import get_launch_path


def generate_launch_description():
    return LaunchDescription(
        [
            DeclareLaunchArgument(
                "db",
                default_value="false",
                description="By default, we do not start a database",
            ),
            DeclareLaunchArgument(
                "debug",
                default_value="false",
                description="By default, we are not in debug mode",
            ),
            DeclareLaunchArgument("use_rviz", default_value="true"),
            declare_frame_prefix_arg(),
            IncludeLaunchDescription(
                PythonLaunchDescriptionSource(
                    str(get_launch_path("static_virtual_joint_tfs.launch.py"))
                ),
                launch_arguments={
                    "frame_prefix": LaunchConfiguration("frame_prefix"),
                }.items(),
            ),
            IncludeLaunchDescription(
                PythonLaunchDescriptionSource(
                    str(get_launch_path("rsp.launch.py"))
                ),
                launch_arguments={
                    "frame_prefix": LaunchConfiguration("frame_prefix"),
                }.items(),
            ),
            IncludeLaunchDescription(
                PythonLaunchDescriptionSource(
                    str(get_launch_path("move_group.launch.py"))
                ),
                launch_arguments={
                    "frame_prefix": LaunchConfiguration("frame_prefix"),
                }.items(),
            ),
            IncludeLaunchDescription(
                PythonLaunchDescriptionSource(
                    str(get_launch_path("moveit_rviz.launch.py"))
                ),
                launch_arguments={
                    "frame_prefix": LaunchConfiguration("frame_prefix"),
                }.items(),
                condition=IfCondition(LaunchConfiguration("use_rviz")),
            ),
            IncludeLaunchDescription(
                PythonLaunchDescriptionSource(
                    str(get_launch_path("warehouse_db.launch.py"))
                ),
                condition=IfCondition(LaunchConfiguration("db")),
            ),
            Node(
                package="controller_manager",
                executable="ros2_control_node",
                parameters=[ConfigFile(str(get_config_path("ros2_controllers.yaml")))],
                remappings=[
                    ("/controller_manager/robot_description", "/robot_description"),
                ],
            ),
            IncludeLaunchDescription(
                PythonLaunchDescriptionSource(
                    str(get_launch_path("spawn_controllers.launch.py"))
                ),
                launch_arguments={
                    "frame_prefix": LaunchConfiguration("frame_prefix"),
                }.items(),
            ),
        ]
    )
