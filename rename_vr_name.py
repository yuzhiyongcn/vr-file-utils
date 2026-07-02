import os
import re
import argparse
import logging


def setup_logging():
    logging.basicConfig(
        level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
    )


def upper_only(parent, file, target_name=None):
    target_name = target_name or file.upper()
    os.rename(os.path.join(parent, file), os.path.join(parent, "_" + target_name))
    os.rename(
        os.path.join(parent, "_" + target_name), os.path.join(parent, target_name)
    )


def is_skip_name(name):
    return name.upper().startswith("FC2")


def rename_vr(input_str):
    # 只在没有分隔符时把连续两个0视为编号分隔符，例如 aqubl00023 -> aqubl-023
    input_str = re.sub(r"(?<![-_])00(\d+)", r"-\1", input_str)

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


def format_vr_name(input_str, case="upper"):
    # 只在没有分隔符时把连续两个0视为编号分隔符，例如 aqubl00023 -> aqubl-023
    input_str = re.sub(r"(?<![-_])00(\d+)", r"-\1", input_str)

    # 文件名可能带有广告前缀，取最后一个“字母+数字”组合做编号主体
    pattern = r"([A-Za-z]+)[-_]?(\d+)"
    matches = list(re.finditer(pattern, input_str))
    if matches:
        match = matches[-1]
        letters = match.group(1)
        if case == "upper":
            letters = letters.upper()
        elif case == "lower":
            letters = letters.lower()
        numbers = match.group(2)
        # 确保数字部分至少2位，不足补零
        if len(numbers) < 2:
            numbers = numbers.zfill(2)
        # 如果数字部分以0开头且长度大于4，则去除首位的0
        elif numbers.startswith("0") and len(numbers) > 4:
            numbers = str(int(numbers))
        return f"{letters}-{numbers}"

    return input_str.upper() if case == "upper" else input_str.lower()


def rename_file_name(file_name):
    stem, ext = os.path.splitext(file_name)
    part = ""
    code_source = stem
    part_matches = list(re.finditer(r"([-_](?:\d+|[A-Za-z]))(?=$|_[^_]*$)", stem))

    for part_match in part_matches:
        possible_code_source = stem[: part_match.start()]
        code_matches = list(re.finditer(r"([A-Za-z]+)[-_]?(\d+)", possible_code_source))
        if not code_matches:
            continue
        # 如果后缀标记与前面紧邻的字母组合能拼成有效编号，说明它是编号本体的一部分
        preceding_letters = re.search(r"([A-Za-z]+)$", possible_code_source)
        if preceding_letters:
            combined = preceding_letters.group(1) + part_match.group(1)
            if re.fullmatch(r"([A-Za-z]+)[-_](\d+)", combined):
                continue
        part = part_match.group(1)
        code_source = possible_code_source
        break

    new_stem = format_vr_name(code_source, case="lower")
    return f"{new_stem}{part}{ext}"


def rename(root):
    for d in os.listdir(root):
        if is_skip_name(d):
            continue

        path = os.path.join(root, d)
        if os.path.isdir(path):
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
        elif os.path.isfile(path):
            new_d = rename_file_name(d)

            if d != new_d:
                if d.upper() == new_d.upper():
                    upper_only(root, d, new_d)
                else:
                    try:
                        os.rename(path, os.path.join(root, new_d))
                        logging.info(f"重命名成功: {d} -> {new_d}")
                    except Exception as e:
                        logging.error(f"重命名失败 {d}: {str(e)}")


def rename_all(root):
    for d in os.listdir(root):
        if is_skip_name(d):
            continue

        if os.path.isdir(os.path.join(root, d)):
            rename(os.path.join(root, d))
            rename_all(os.path.join(root, d))


def clean_empty_dirs(root):
    for dirpath, dirnames, _ in os.walk(root, topdown=False):
        if dirpath == root:
            continue
        if is_skip_name(os.path.basename(dirpath)):
            continue
        try:
            if not os.listdir(dirpath):
                os.rmdir(dirpath)
                logging.info(f"清理空目录: {dirpath}")
        except Exception as e:
            logging.error(f"清理空目录失败 {dirpath}: {str(e)}")


def main():
    target = r"Z:\pikpak\new2d"

    if not os.path.exists(target):
        logging.error(f"路径不存在: {target}")
        return

    try:
        rename(target)
        rename_all(target)
        clean_empty_dirs(target)
    except Exception as e:
        logging.error(f"处理过程中发生错误: {str(e)}")


if __name__ == "__main__":
    setup_logging()
    main()
