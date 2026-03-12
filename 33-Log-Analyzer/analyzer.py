from collections import Counter

def analyze(entries):

    ip_counter = Counter()
    status_counter = Counter()

    for e in entries:
        ip_counter[e["ip"]] += 1
        status_counter[e["status"]] += 1

    return ip_counter, status_counter


def detect_suspicious_ips(ip_counter):

    alerts = []

    for ip,count in ip_counter.items():
        if count > 3:
            alerts.append((ip,count))

    return alerts