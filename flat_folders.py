import os
import shutil
from move_folders import move_folder


def flat(source, destination):
    """
    将源文件夹中所有子文件夹内的文件和子文件夹移动到目标文件夹.

    Args:
        source: 源文件夹路径.
        destination: 目标文件夹路径.
    """
    if not os.path.exists(destination):
        os.makedirs(destination)

    for item in os.listdir(source):
        folder = os.path.join(source, item)
        for sub_item in os.listdir(folder):
            sub_folder = os.path.join(folder, sub_item)
            if os.path.isdir(sub_folder):
                move_folder(sub_folder, destination)


source = "Z:\\总仓库-VR\\待分配到编号"
dest = "Z:\\总仓库-VR\\temp"

flat(source, dest)
