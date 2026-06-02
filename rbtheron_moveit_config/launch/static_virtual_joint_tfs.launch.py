import sys
from pathlib import Path

from launch import LaunchDescription
from launch.actions import OpaqueFunction
from moveit_configs_utils.launches import generate_static_virtual_joint_tfs_launch

sys.path.append(str(Path(__file__).resolve().parent))

from rbtheron_moveit_launch_utils import build_moveit_config
from rbtheron_moveit_launch_utils import declare_frame_prefix_arg


def launch_setup(context, *args, **kwargs):
    moveit_config = build_moveit_config(context)
    return list(generate_static_virtual_joint_tfs_launch(moveit_config).entities)


def generate_launch_description():
    return LaunchDescription(
        [
            declare_frame_prefix_arg(),
            OpaqueFunction(function=launch_setup),
        ]
    )
