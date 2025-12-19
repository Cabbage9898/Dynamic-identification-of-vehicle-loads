import os
import argparse
'''
对文件进行重新命名，需要指定文件地址及start_number 
'''


def rename_jpg_files(folder_path, start_number=111):
    """
    重命名文件夹中的所有.jpg文件，从指定的数字开始

    Args:
        folder_path: 包含jpg文件的文件夹路径
        start_number: 起始编号（默认为111，会格式化为0111）
    """
    # 检查文件夹是否存在
    if not os.path.exists(folder_path):
        print(f"错误：文件夹 '{folder_path}' 不存在")
        return

    # 获取所有.jpg文件
    jpg_files = [f for f in os.listdir(folder_path) if f.lower().endswith('.jpg')]

    if not jpg_files:
        print("文件夹中没有找到.jpg文件")
        return

    # 按文件名排序（可选，如果需要按特定顺序重命名）
    jpg_files.sort()

    print(f"找到 {len(jpg_files)} 个.jpg文件")
    print("开始重命名...")

    # 重命名文件
    success_count = 0
    for i, filename in enumerate(jpg_files):
        # 生成新的文件名，格式化为4位数字（从0111开始）
        new_number = start_number + i
        new_filename = f"{new_number:04d}.jpg"

        # 完整的旧文件路径和新文件路径
        old_path = os.path.join(folder_path, filename)
        new_path = os.path.join(folder_path, new_filename)

        # 检查新文件名是否已存在
        if os.path.exists(new_path):
            print(f"警告：文件 {new_filename} 已存在，跳过重命名 {filename}")
            continue

        try:
            # 重命名文件
            os.rename(old_path, new_path)
            print(f"重命名: {filename} -> {new_filename}")
            success_count += 1
        except Exception as e:
            print(f"重命名 {filename} 时出错: {e}")

    print(f"\n重命名完成！成功重命名 {success_count} 个文件")


def main():
    # 设置命令行参数
    parser = argparse.ArgumentParser(description='重命名.jpg文件')
    parser.add_argument('folder', help='包含jpg文件的文件夹路径')
    parser.add_argument('-s', '--start', type=int, default=111,
                        help='起始编号（默认为111，生成0111.jpg）')

    args = parser.parse_args()

    # 执行重命名
    rename_jpg_files(args.folder, args.start)


# 如果直接运行脚本，使用示例
if __name__ == "__main__":
    # 方法1：使用命令行参数（推荐）
    # 在命令行运行: python rename_script.py /path/to/your/folder -s 111

    # 方法2：直接在代码中指定路径（取消注释使用）
    folder_path = "C:/Users/Administrator/Desktop/啊"  # 修改为你的文件夹路径
    rename_jpg_files(folder_path, 200)