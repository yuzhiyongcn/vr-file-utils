import os
import re
import shutil

_from = 'Z:\\总仓库-VR\\missing'
_to = 'Z:\\总仓库-VR\\VR-编号'


def get_video_folders(folder):
    folders = {}
    for d in os.listdir(folder):
        if os.path.isdir(os.path.join(folder, d)):
            folders[d] = os.path.join(folder, d)
            folders.update(get_video_folders(os.path.join(folder, d)))
    return {key: value for key, value in folders.items() if startwith_alphabet(key)}


def startwith_alphabet(string):
    return re.match('^[a-zA-Z]', string) is not None


def to_category(string):
    return re.match('(^[a-zA-Z]+).*', string).group(1)


def move_to(folder, dest):
    try:
        shutil.move(folder, dest)
    except Exception as e:
        print('移动失败: {}'.format(e))
        pass


def restore_to(_from, _to):
    folders = get_video_folders(_from)
    to_folders = get_video_folders(_to)
    # print(folders)
    # print(to_folders)
    for d in folders:
        category = to_category(d)
        if category in to_folders:
            print('开始移动: {} --> {}'.format(d, to_folders[category]))
            move_to(folders[d], to_folders[category])


restore_to(_from, _to)