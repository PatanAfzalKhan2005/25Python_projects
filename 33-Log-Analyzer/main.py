from parser import parse_line
from analyzer import analyze, detect_suspicious_ips
from visualizer import plot_status

LOG_FILE = "logs/sample.log"

def load_logs(file):

    entries = []

    with open(file) as f:
        for line in f:
            data = parse_line(line)

            if data:
                entries.append(data)

    return entries


def main():

    entries = load_logs(LOG_FILE)

    ip_counter, status_counter = analyze(entries)

    print("\nTotal Requests:",len(entries))

    print("\nTop IPs:")
    for ip,count in ip_counter.most_common(5):
        print(ip,"-",count)

    print("\nStatus Codes:")
    for code,count in status_counter.items():
        print(code,"-",count)

    alerts = detect_suspicious_ips(ip_counter)

    if alerts:
        print("\n⚠ Suspicious IP Activity:")
        for ip,count in alerts:
            print(ip,"->",count,"requests")

    plot_status(status_counter)


if __name__ == "__main__":
    main()