import os
import re
import argparse
import logging


def setup_logging():
    logging.basicConfig(
        level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
    )


def upper_only(parent, file):
    os.rename(os.path.join(parent, file), os.path.join(parent, "_" + file.upper()))
    os.rename(
        os.path.join(parent, "_" + file.upper()), os.path.join(parent, file.upper())
    )


def rename_vr(input_str):
    # 先处理连续两个0的情况
    input_str = re.sub(r"00(\d+)", r"-\1", input_str)

    # 匹配字母和数字部分，确保格式为"字母-数字"
    pattern = r"([A-Za-z]+)[-_]?(\d+)"
    match = re.search(pattern, input_str)
    if match:
        letters = match.group(1).upper()
        numbers = match.group(2)
        # 确保数字部分至少2位，不足补零
        if len(numbers) < 2:
            numbers = numbers.zfill(2)
        # 如果数字部分以0开头且长度大于4，则去除首位的0
        elif numbers.startswith("0") and len(numbers) > 4:
            numbers = str(int(numbers))
        return f"{letters}-{numbers}"
    else:
        # 如果没有匹配到模式，返回原始字符串的大写形式
        return input_str.upper()


def rename(root):
    for d in os.listdir(root):
        if os.path.isdir(os.path.join(root, d)):
            new_d = d.replace("[98t.tv]", "")
            new_d = new_d.replace("13dsvr", "dsvr")
            new_d = new_d.replace("vr00", "vr-")
            new_d = new_d.replace("km00", "km-")
            new_d = new_d.replace("第一會所新片@SIS001@", "")
            new_d = re.sub(r"-1$", "", new_d)
            new_d = re.sub(r"PL$", "", new_d)
            new_d = re.sub(r"-A$", "", new_d)
            new_d = rename_vr(new_d)

            new_d = new_d.upper()

            if d != new_d:
                if d.upper() == new_d:
                    upper_only(root, d)
                else:
                    try:
                        os.rename(os.path.join(root, d), os.path.join(root, new_d))
                        logging.info(f"重命名成功: {d} -> {new_d}")
                    except Exception as e:
                        logging.error(f"重命名失败 {d}: {str(e)}")


def rename_all(root):
    for d in os.listdir(root):
        if os.path.isdir(os.path.join(root, d)):
            rename(os.path.join(root, d))
            rename_all(os.path.join(root, d))


def main():
    target = r"Y:\pikpak\1"

    if not os.path.exists(target):
        logging.error(f"路径不存在: {target}")
        return

    try:
        rename(target)
    except Exception as e:
        logging.error(f"处理过程中发生错误: {str(e)}")


if __name__ == "__main__":
    setup_logging()
    main()
