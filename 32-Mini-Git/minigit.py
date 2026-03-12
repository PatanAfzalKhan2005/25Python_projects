import sys
from repo import init_repo, add_file, commit, log, status

command = sys.argv[1]

if command == "init":
    init_repo()

elif command == "add":
    add_file(sys.argv[2])

elif command == "commit":
    commit(sys.argv[2])

elif command == "log":
    log()

elif command == "status":
    status()

else:
    print("Unknown command")