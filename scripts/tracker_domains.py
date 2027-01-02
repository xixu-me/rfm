import sys
from ipaddress import ip_address
from urllib.parse import urlsplit


def tracker_domain(line):
    url = line.partition("#")[0].strip()
    try:
        hostname = urlsplit(url).hostname
    except ValueError:
        return None

    if not hostname:
        return None

    try:
        ip_address(hostname)
    except ValueError:
        return hostname.lower()
    return None


if __name__ == "__main__":
    for line in sys.stdin:
        domain = tracker_domain(line)
        if domain:
            print(domain)
