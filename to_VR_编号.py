import os
from move_folders import move_folder


def find_prefix_folder(destination, prefix):
    for item in os.listdir(destination):
        if item.startswith(prefix):
            return os.path.join(destination, item)

    if len(prefix) == 2:
        return None

    return find_prefix_folder(destination, prefix[:2])


def to_unit_code(source, destination):
    for item in os.listdir(source):
        prefix = item.split("-")[0]
        prefix_folder = find_prefix_folder(destination, prefix)
        if prefix_folder is None:
            print(f"未找到编号: {prefix}")
            continue
        source_item = os.path.join(source, item)
        if os.path.isdir(source_item):
            move_folder(source_item, prefix_folder)


to_unit_code("Z:\\总仓库-VR\\temp", "Z:\\总仓库-VR\\VR-编号")
