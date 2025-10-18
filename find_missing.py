import os
import re
import shutil

missing = 'Z:\\总仓库-VR\\missing'
src = 'F:\\OTHERS\\VR-nice'
dest = 'Z:\\总仓库-VR\\VR-nice'


def move_to(folder, dest):
    try:
        shutil.move(folder, dest)
    except Exception as e:
        print('{} 已经被移动过了'.format(folder))
        pass


def get_sub_folders(folder):
    folders = {}
    for d in os.listdir(folder):
        if os.path.isdir(os.path.join(folder, d)):
            folders[d] = os.path.join(folder, d)
            folders.update(get_sub_folders(os.path.join(folder, d)))
    return {key: value for key, value in folders.items() if startwith_alphabet(key)}


def startwith_alphabet(string):
    return re.match('^[a-zA-Z]', string) is not None


def find_missing(src, dest):
    src_folders = get_sub_folders(src)
    dest_folders = get_sub_folders(dest)
    for dest_folder in dest_folders:
        if dest_folder not in src_folders:
            move_to(dest_folders[dest_folder], missing)
            print('发现多余文件夹: {}'.format(dest_folder))


find_missing(src, dest)