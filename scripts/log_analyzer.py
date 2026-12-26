"""Web server log analyzer for Apache / Nginx access logs."""
import argparse
import re
import sys
from collections import Counter

# Matches: IP ident user [time] "METHOD /path PROTOCOL" status
LINE = re.compile(r'^(\S+) \S+ \S+ \[[^\]]+\] "(\S+) (\S+)[^"]*" (\d{3})')


def analyze(lines):
    total = 0
    ips, pages, statuses, not_found = Counter(), Counter(), Counter(), Counter()
    for line in lines:
        match = LINE.match(line)
        if not match:
            continue
        ip, _method, path, status = match.groups()
        total += 1
        ips[ip] += 1
        pages[path] += 1
        statuses[status] += 1
        if status == "404":
            not_found[path] += 1
    return total, ips, pages, statuses, not_found


def section(title, counter, top):
    rows = [f"\n{title}"]
    rows += [f"  {count:>5}  {name}" for name, count in counter.most_common(top)]
    if not counter:
        rows.append("  none")
    return rows


def main():
    parser = argparse.ArgumentParser(description="Summarise a web server access log.")
    parser.add_argument("logfile")
    parser.add_argument("--top", type=int, default=5, help="rows per section (default 5)")
    parser.add_argument("--output", default="report.txt", help="report file (default report.txt)")
    args = parser.parse_args()

    try:
        with open(args.logfile, encoding="utf-8-sig", errors="replace") as handle:
            total, ips, pages, statuses, not_found = analyze(handle)
    except OSError as error:
        sys.exit(f"Cannot read log file: {error}")

    if total == 0:
        sys.exit("No access log lines found in this file.")

    report = ["===== Log Analysis Report =====",
              f"Total requests : {total}",
              f"Unique IPs     : {len(ips)}",
              f"404 errors     : {statuses['404']}"]
    report += section("Status codes", statuses, args.top)
    report += section("Most requested pages", pages, args.top)
    report += section("Top IP addresses", ips, args.top)
    report += section("Pages returning 404", not_found, args.top)

    text = "\n".join(report)
    print(text)
    with open(args.output, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()