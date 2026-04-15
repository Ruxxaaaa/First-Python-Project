import os
import hashlib

def get_hash(file_path):
    return None

def calculate_checksum(file_path):
    try:
        with open(file_path, "r", encoding = 'utf-8') as file:
            content = file.read()
            if not content:
                print(f"Файл {file_path} пуст.")
                return None
            content_bytes = content.encode('utf-8')
            return hashlib.sha256(content_bytes).hexdigest()
    except PermissionError:
        print(f"ошибка доступа к файлу {file_path}.")
    except Exception as e:
        print(f"Неизвкстная ошибка: {e}.")
    return None

file_path = "/Users/ruxa/PycharmProjects/PythonProject/TASK 1/test_files_1/mamedov_ruslan.txt"
checksum = calculate_checksum("/Users/ruxa/PycharmProjects/PythonProject/TASK 1/test_files_1/mamedov_ruslan.txt")
if checksum is not None:
    with open(f"{file_path}.checksum", "w", encoding="utf-8") as checksum_file:
        checksum_file.write(str(checksum))
    print("Контрольная сумма сохранена.")

def verify_checksum(file_path):
    current_checksum = int(calculate_checksum("/Users/ruxa/PycharmProjects/PythonProject/TASK 1/test_files_1/mamedov_ruslan.txt"), 16)
    if current_checksum is None:
        return
    try:
        with open(f"{file_path}.checksum", "r", encoding="utf-8") as checksum_file:
            saved_checksum = int(checksum_file.read(),16)

    except FileNotFoundError:
        log_message = f"{file_path}: Контрольная сумма отсутствует. \n"
    else:
        if current_checksum == saved_checksum:
            log_message = f'{file_path}: OK\n'
        else:
            log_message = f"{file_path}: Изменен!\n"
    with open("audit.log", 'a', encoding='utf-8') as log_file:
        log_file.write(log_message)
verify_checksum("/Users/ruxa/PycharmProjects/PythonProject/TASK 1/test_files_1/mamedov_ruslan.txt")

directory = "./"
for filename in os.listdir(directory):
    file_path = os.path.join(directory, filename)
    if os.path.isfile(file_path) and not filename.endswith(".checksum"):
        verify_checksum(file_path)

def check_directory(path):
    for root, dirs, files in os.walk(path):
        for filename in files:
            if filename.endswith(".checksum"):
                file_path = os.path.join(root, filename)
                verify_checksum(file_path)

check_directory("./")


