"""Application health checker: reports UP or DOWN based on the HTTP status code."""
import argparse
import ssl
import sys
import urllib.error
import urllib.request
from datetime import datetime

LOG_FILE = "health.log"


def check(url, timeout=5, insecure=False):
    """Return (is_up, detail) for the given URL."""
    context = ssl._create_unverified_context() if insecure else None
    try:
        with urllib.request.urlopen(url, timeout=timeout, context=context) as response:
            return 200 <= response.status < 400, f"HTTP {response.status}"
    except urllib.error.HTTPError as error:  # 4xx and 5xx responses
        return False, f"HTTP {error.code}"
    except Exception as error:  # no response, DNS failure, timeout, bad URL
        return False, f"No response ({error})"


def main():
    parser = argparse.ArgumentParser(description="Check whether an application is UP or DOWN.")
    parser.add_argument("url", help="for example https://example.com")
    parser.add_argument("--timeout", type=float, default=5, help="seconds to wait (default 5)")
    parser.add_argument("--insecure", action="store_true", help="allow self-signed certificates")
    args = parser.parse_args()

    is_up, detail = check(args.url, args.timeout, args.insecure)
    status = "UP" if is_up else "DOWN"
    line = f"{datetime.now():%Y-%m-%d %H:%M:%S} | {status:4} | {args.url} | {detail}"

    print(line)
    with open(LOG_FILE, "a", encoding="utf-8") as log:
        log.write(line + "\n")

    sys.exit(0 if is_up else 1)


if __name__ == "__main__":
    main()