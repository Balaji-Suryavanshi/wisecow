# Wisecow on Kubernetes with CI/CD and TLS

Containerisation and deployment of the [Wisecow](https://github.com/nyrahul/wisecow) application for the AccuKnox DevOps Trainee practical assessment.

## Architecture

`git push` -> GitHub Actions builds the image -> GitHub Container Registry -> self-hosted runner deploys to Minikube -> NGINX Ingress serves HTTPS

## Repository layout

| Path | Purpose |
|---|---|
| `wisecow.sh` | Application source |
| `Dockerfile` | Container image |
| `k8s/` | Deployment, Service and TLS Ingress |
| `.github/workflows/ci-cd.yml` | Build, push and deploy pipeline |
| `scripts/` | [Problem Statement 2](scripts/README.md) |

## CI/CD

On every push to `main`, the image is built and pushed to `ghcr.io/balaji-suryavanshi/wisecow`, then a self-hosted runner deploys it to Minikube.

## Setup (Windows, PowerShell)

```
minikube start --driver=docker
minikube addons enable ingress
& "C:\Program Files\Git\usr\bin\openssl.exe" req -x509 -nodes -days 365 -newkey rsa:2048 -keyout $HOME\tls.key -out $HOME\tls.crt -subj "/CN=wisecow.local" -addext "subjectAltName=DNS:wisecow.local"
kubectl create secret tls wisecow-tls --cert=$HOME\tls.crt --key=$HOME\tls.key
kubectl apply -f k8s/
```

Add `127.0.0.1 wisecow.local` to the hosts file, run `minikube tunnel` as administrator, then open https://wisecow.local

## Screenshots

### Pipeline
![Pipeline](docs/actions.jpeg)

### Application over HTTPS
![HTTPS](docs/https.jpeg)

### Deployed image tag
![Deployment](docs/deployment.jpeg)

## Notes

- The certificate is self-signed, so the browser shows "Not secure".
- TLS terminates at the Ingress.
- `wisecow.sh` handles one connection at a time.
