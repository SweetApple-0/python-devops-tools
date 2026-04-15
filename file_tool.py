import os
import shutil

def batch_process_files(source_dir, target_dir):
    # 如果目标文件夹不存在，就创建
    if not os.path.exists(target_dir):
        os.mkdir(target_dir)

    # 遍历源文件夹
    for filename in os.listdir(source_dir):
        # 只处理 txt 文件
        if filename.endswith(".txt"):
            source_path = os.path.join(source_dir, filename)
            target_path = os.path.join(target_dir, filename)

            # 复制文件
            shutil.copy(source_path, target_path)
            print(f"已复制：{filename}")

if __name__ == "__main__":
    # 源目录 & 目标目录
    SOURCE = "test_files"
    TARGET = "processed_files"
    batch_process_files(SOURCE, TARGET)