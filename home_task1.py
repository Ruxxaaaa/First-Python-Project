import os
import shutil
import hashlib
from pathlib import Path

def checksum_f_dir(dir_1):
    list_1 = []
    for file_1 in dir_1.iterdir():
        with open(file_1, "r", encoding = "utf-8") as f_file:
            content_1 = f_file.read()
            if not content_1:
                print(f"Файл {f_file} пуст.")
                return None
        content_bytes_1 = content_1.encode('utf-8')
        checksum_1 = hashlib.sha256(content_bytes_1).hexdigest()
        list_1.append(checksum_1)
    return list_1

path_f_dir = Path('/Users/ruxa/PycharmProjects/PythonProject/TASK 1/test_files_1/test_files_2')

dir_1 = "/Users/ruxa/PycharmProjects/PythonProject/TASK 1/test_files_1/test_files_2"
dir_2 = "/Users/ruxa/PycharmProjects/PythonProject/TASK 1/test_files_1/copied_dir"
shutil.copytree(dir_1, dir_2)

def checksum_s_dir(dir_2):
    list_2 = []
    for file_2 in dir_2.iterdir():
        with open(file_2, 'r', encoding = 'utf-8') as s_file:
            content_2 = s_file.read()
            if not content_2:
                print(f'Файл {s_file} пуст.')
                return None
        content_bytes_2 = content_2.encode('utf-8')
        checksum_2 = hashlib.sha256(content_bytes_2).hexdigest()
        list_2.append(checksum_2)
    return list_2

path_s_dir = Path("/Users/ruxa/PycharmProjects/PythonProject/TASK 1/test_files_1/copied_dir")

def verify_checksum(list_1, list_2):
    flag = True
    if list_1 == list_2:
        flag = True
    else:
        flag = False
    with open('backup.log', 'w', encoding = "utf-8") as f:
        if flag == True:
            f.write("Проверка прошла успешно!")
        else:
            f.write("Проверка провалена")
    return

verify_checksum(checksum_f_dir(path_f_dir), checksum_s_dir(path_s_dir))
