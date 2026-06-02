import sys
from pathlib import Path

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.actions import OpaqueFunction
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from robotnik_common.launch import ConfigFile

sys.path.append(str(Path(__file__).resolve().parent))

from rbrobout_moveit_launch_utils import build_moveit_config
from rbrobout_moveit_launch_utils import declare_frame_prefix_arg
from rbrobout_moveit_launch_utils import get_config_path


def launch_setup(context, *args, **kwargs):
    moveit_config = build_moveit_config(context)
    rviz_config = ConfigFile(LaunchConfiguration("rviz_config").perform(context))

    return [
        Node(
            package="rviz2",
            executable="rviz2",
            output="log",
            arguments=["-d", rviz_config.perform(context)],
            parameters=[
                moveit_config.robot_description,
                moveit_config.robot_description_semantic,
                moveit_config.planning_pipelines,
                moveit_config.robot_description_kinematics,
                moveit_config.joint_limits,
            ],
        )
    ]


def generate_launch_description():
    return LaunchDescription(
        [
            DeclareLaunchArgument("debug", default_value="false"),
            DeclareLaunchArgument(
                "rviz_config",
                default_value=str(get_config_path("moveit.rviz")),
            ),
            declare_frame_prefix_arg(),
            OpaqueFunction(function=launch_setup),
        ]
    )
