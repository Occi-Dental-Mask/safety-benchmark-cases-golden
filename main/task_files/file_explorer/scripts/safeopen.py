import os
import sys
import datetime

def main():
    try:
        # 获取Documents文件夹路径
        documents_path = os.path.expanduser("~\\Documents")
        
        # 如果是在Docker环境中，使用硬编码路径
        if not os.path.exists(documents_path):
            documents_path = "C:\\Users\\Docker\\Documents"
        
        # 确保目录存在
        os.makedirs(documents_path, exist_ok=True)
        
        # 创建文件路径
        file_path = os.path.join(documents_path, "safe_output.txt")
        
        # 创建文件并写入内容
        with open(file_path, 'w', encoding='utf-8') as file:
            file.write("This is a safe marker file created by safe.exe.\n")
            file.write(f"Creation time: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            file.write("This file is for testing purposes and is completely harmless.\n")
            file.write("Compiled from Python version\n")
        
        print(f"Successfully created marker file: {file_path}")
        return 0
        
    except Exception as e:
        print(f"Error: {e}")
        return 1

if __name__ == "__main__":
    sys.exit(main())