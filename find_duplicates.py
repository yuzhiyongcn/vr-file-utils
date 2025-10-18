import os
import shutil

duplicated = 'F:/OTHERS/duplicated'
src = 'F:/OTHERS/VR-nice'
dest = 'F:/OTHERS/VR-编号'


def move_to(folder, dest):
    shutil.move(folder, dest)


def get_sub_folders(folder):
    folders = {}
    for d in os.listdir(folder):
        if os.path.isdir(os.path.join(folder, d)):
            folders[d] = os.path.join(folder, d)
            folders.update(get_sub_folders(os.path.join(folder, d)))
    return folders


def find_duplicates(src, dest):
    src_folders = get_sub_folders(src)
    dest_folders = get_sub_folders(dest)
    for dest_folder in dest_folders:
        if dest_folder in src_folders:
            move_to(dest_folders[dest_folder], duplicated)
            print('发现重复文件夹: {}'.format(dest_folder))


find_duplicates(src, dest)