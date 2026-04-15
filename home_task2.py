import os
from pathlib import Path

def find_word(word, dir_path):
    list = []
    for file in dir_path.iterdir():
        with open(file, 'r', encoding = 'utf-8') as f1:
            content = f1.read()
            list.append(content)
            for i in list:
                if word in i:
                    with open("keyword_search.log", "a", encoding = 'utf-8') as f2:
                        f2.write(file.name + '\n')
                    continue

    return

p = Path("/Users/ruxa/PycharmProjects/PythonProject/TASK 1/test_files_1/test_files_2")
print(find_word("some", p))


