import os
import time
from utils import hash_content, write_file

COMMITS_DIR = ".minigit/commits"

def create_commit(message, files):

    timestamp = str(time.time())
    content = message + timestamp + str(files)

    commit_id = hash_content(content)

    commit_data = f"Message: {message}\nTime: {timestamp}\nFiles:\n"

    for f in files:
        commit_data += f"{f}\n"

    write_file(f"{COMMITS_DIR}/{commit_id}", commit_data)

    return commit_id