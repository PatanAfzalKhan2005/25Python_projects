import os
from utils import write_file, read_file
from objects import create_commit

INDEX = ".minigit/index"

def init_repo():
    os.makedirs(".minigit", exist_ok=True)
    os.makedirs(".minigit/commits", exist_ok=True)

    write_file(INDEX, "")
    print("Initialized empty MiniGit repository")

def add_file(filename):

    data = read_file(INDEX)
    data += filename + "\n"

    write_file(INDEX, data)
    print("Added:", filename)

def commit(message):

    files = read_file(INDEX).splitlines()

    if not files:
        print("Nothing to commit")
        return

    commit_id = create_commit(message, files)

    write_file(INDEX, "")
    print("Committed as", commit_id)

def log():

    commits = os.listdir(".minigit/commits")

    for c in reversed(commits):
        print("\nCommit:", c)
        print(open(f".minigit/commits/{c}").read())

def status():

    files = read_file(INDEX).splitlines()

    print("Staged files:")
    for f in files:
        print("-", f)