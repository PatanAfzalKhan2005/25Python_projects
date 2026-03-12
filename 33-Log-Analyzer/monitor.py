import time
from parser import parse_line

def monitor_log(file):

    print("Monitoring logs...\n")

    with open(file,"r") as f:

        f.seek(0,2)

        while True:
            line = f.readline()

            if not line:
                time.sleep(1)
                continue

            data = parse_line(line)

            if data:
                print("New Request:",data)