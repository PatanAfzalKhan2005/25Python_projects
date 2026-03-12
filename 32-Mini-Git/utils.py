import hashlib
import os

def hash_content(content):
    return hashlib.sha1(content.encode()).hexdigest()

def write_file(path, data):

    directory = os.path.dirname(path)

    if directory and not os.path.exists(directory):
        os.makedirs(directory)

    with open(path, "w") as f:
        f.write(data)

def read_file(path):
    if os.path.exists(path):
        with open(path) as f:
            return f.read()
    return ""