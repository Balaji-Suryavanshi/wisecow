# Problem Statement 2

Two objectives, written in Python 3 (standard library only).

## Application Health Checker

`python health_checker.py <url>`

Reports UP (HTTP 200-399) or DOWN (error status or no response) and appends the result to `health.log`. Use `--insecure` for self-signed certificates.

## Log File Analyzer

`python log_analyzer.py <access.log>`

Reports total requests, 404 errors, status codes, top pages and top IPs, and saves the report to `report.txt`.

To analyse the Wisecow ingress logs:

`kubectl logs -n ingress-nginx deploy/ingress-nginx-controller | Out-File ingress.log -Encoding utf8`

## Screenshots

### Health checker
![Health checker](screenshots/health.jpeg)

### Log analyzer
![Log analyzer](screenshots/logs.jpeg)
