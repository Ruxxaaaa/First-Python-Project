import os

def find_files(path):
    files = [f for f in os.listdir('.') if os.path.isfile(f)]
    files.sort(key=os.path.getsize)
    with open("sortedfiles.log", "a", encoding = "utf-8") as f:
        f.write(" ,".join(files))
    return

find_files("/Users/ruxa/PycharmProjects/PythonProject/TASK 1/test_files_1")