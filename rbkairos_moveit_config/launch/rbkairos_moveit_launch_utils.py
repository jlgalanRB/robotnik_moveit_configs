from pathlib import Path

from ament_index_python.packages import get_package_share_directory
from launch.substitutions import LaunchConfiguration
from launch.actions import DeclareLaunchArgument
from moveit_configs_utils import MoveItConfigsBuilder
from robotnik_common.launch import ConfigFile


PACKAGE_NAME = "rbkairos_moveit_config"
ROBOT_NAME = "rbkairos_plus"


def declare_frame_prefix_arg():
    return DeclareLaunchArgument(
        "frame_prefix",
        default_value="robot_",
        description="Prefix for TF frames and joint names",
    )


def get_config_path(*parts: str) -> Path:
    return Path(get_package_share_directory(PACKAGE_NAME), "config", *parts)


def get_launch_path(*parts: str) -> Path:
    return Path(get_package_share_directory(PACKAGE_NAME), "launch", *parts)


def get_ros2_controllers_config(context) -> str:
    return ConfigFile(str(get_config_path("ros2_controllers.yaml"))).perform(context)


def build_moveit_config(context):
    builder = MoveItConfigsBuilder(ROBOT_NAME, package_name=PACKAGE_NAME)
    frame_prefix = LaunchConfiguration("frame_prefix")

    builder.robot_description(
        file_path="config/rbkairos_plus.urdf.xacro",
        mappings={
            "prefix": frame_prefix,
            "initial_positions_file": ConfigFile(
                str(get_config_path("initial_positions.yaml"))
            ),
        },
    )
    builder.robot_description_semantic(
        file_path="config/rbkairos_plus.srdf",
        mappings={
            "prefix": frame_prefix,
        },
    )
    builder.robot_description_kinematics(
        file_path=ConfigFile(str(get_config_path("kinematics.yaml"))).perform(context)
    )
    builder.joint_limits(
        file_path=ConfigFile(str(get_config_path("joint_limits.yaml"))).perform(context)
    )
    builder.trajectory_execution(
        file_path=ConfigFile(
            str(get_config_path("moveit_controllers.yaml"))
        ).perform(context)
    )
    builder.pilz_cartesian_limits(
        file_path=ConfigFile(
            str(get_config_path("pilz_cartesian_limits.yaml"))
        ).perform(context)
    )

    return builder.to_moveit_configs()
