import os
import shutil


def move_folder(source, destination):
    print(f"移动文件夹: {source} --> {destination}")

    destination_folder = os.path.join(destination, os.path.basename(source))
    if not os.path.exists(destination_folder):
        os.makedirs(destination_folder)

    for item in os.listdir(source):
        source_item = os.path.join(source, item)
        destination_item = os.path.join(destination_folder, item)
        if os.path.isfile(source_item):
            shutil.move(source_item, destination_item)
        elif os.path.isdir(source_item):
            destination_folder = os.path.join(destination_folder, item)

            move_folder(source_item, destination_folder)
            # 删除空文件夹
            os.rmdir(source_item)

    os.rmdir(source)


# move_folder("d:\\temp\\1\\ttf", "d:\\temp\\2")
