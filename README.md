# DevOps CI/CD — Flask + Docker + Nginx + Azure

A full DevOps pipeline demo: Flask app containerised with Docker, load-balanced by Nginx,
deployed to an Azure VM via GitHub Actions CI/CD.

---

## Tech Stack
- **App** — Python / Flask
- **Containerisation** — Docker, Docker Compose
- **Reverse proxy / LB** — Nginx
- **Database** — MySQL (via PyMySQL)
- **CI/CD** — GitHub Actions
- **Cloud** — Azure VM
- **IaC** — Terraform

---

## Local Setup

```bash
# 1. Clone
git clone https://github.com/<your-username>/Devops-CICD.git
cd Devops-CICD

# 2. Copy env template and fill in values
cp .env.example .env

# 3. Run with Docker Compose
docker compose up -d

# 4. Open
#   flask-app-1 → http://localhost:8001
#   flask-app-2 → http://localhost:8002
#   via Nginx   → http://localhost:80
```

---

## Connect to Azure VM

```bash
# Replace <key-path> and <vm-ip> with your own values (never commit these)
ssh -i "<key-path>" azureuser@<vm-ip>
```

---

## Useful Docker commands

```bash
docker ps                        # running containers
docker logs -f flask-app-1       # tail logs
docker compose pull              # pull latest images
docker compose up -d             # start / update
docker compose down              # stop all
```

---

## Running Tests

```bash
pip install -r requirements.txt
pytest FlaskWebProject1/tests/ -v
```

---

## API Endpoints

| Route | Description |
|---|---|
| `GET /` | Instance status dashboard |
| `GET /hello/<name>` | Greeting + random data |
| `GET /add/<a>/<b>` | Integer addition |
| `GET /data` | Random fruit / animal / colour |
| `GET /mysql-time` | MySQL connectivity check |
| `GET /version` | Instance name + version |
| `GET /db` | Alternative DB check (views.py) |
