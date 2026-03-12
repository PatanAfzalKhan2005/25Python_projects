import re

LOG_PATTERN = r'(\d+\.\d+\.\d+\.\d+).*"(GET|POST).*" (\d+)'

def parse_line(line):

    match = re.search(LOG_PATTERN, line)

    if match:
        return {
            "ip": match.group(1),
            "method": match.group(2),
            "status": match.group(3)
        }

    return None