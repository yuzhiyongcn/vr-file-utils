import hashlib
import os


def calculate_hash(file_path):
    """计算文件的SHA-256哈希值"""
    hash_sha256 = hashlib.sha256()
    with open(file_path, "rb") as f:
        for chunk in iter(lambda: f.read(4096), b""):
            hash_sha256.update(chunk)
    return hash_sha256.hexdigest()


def modify_mkv(file_path, output_path):
    """在MKV文件中插入无关数据以改变哈希值"""
    with open(file_path, "rb") as f:
        data = f.read()

    # 在文件末尾添加一些无关的数据
    additional_data = b"\x00\x00\x00\x00"
    modified_data = data + additional_data

    with open(output_path, "wb") as f:
        f.write(modified_data)


def list_mkv_files(directory):
    """列出目录下所有的 .mkv 文件并返回它们的绝对路径列表"""
    mkv_files = []
    for root, dirs, files in os.walk(directory):
        for file in files:
            if file.endswith(".mkv"):
                absolute_path = os.path.abspath(os.path.join(root, file))
                mkv_files.append(absolute_path)
    return mkv_files


for input_file in list_mkv_files(r"D:\down"):
    output_file = input_file.replace("down", "down\output")

    directory = os.path.dirname(output_file)
    if not os.path.exists(directory):
        os.makedirs(directory)

    modify_mkv(input_file, output_file)
    print(f"File: {input_file}")
    print()
