import os
def file_info(path):
    if not os.path.exists(path):
        raise FileNotFoundError
    return os.path.basename(path), os.stat(path).st_size

def count_lines(path):
    counter= 0
    with open(path, 'r', encoding='utf-8') as f:
        for i in f.readlines():
            counter+=1
    return counter

def filter_by_extension(path, extension= '.csv'):
    extension_list = []
    for filename in sorted(os.listdir(path)):
        if filename.endswith(extension):
            extension_list.append(filename)
    return extension_list

def ensure_folder(folder):
    if not os.path.exists(folder):
        os.makedirs(folder)

def write_text(path,txt):
    with open(path, 'w', encoding='utf-8') as f:
        f.write(txt)

def append_text(path,txt):
    with open(path, 'a', encoding='utf-8') as f:
        f.write(txt)
