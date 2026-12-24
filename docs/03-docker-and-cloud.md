# 3. Docker Workflow, Container Networking & Cloud Deployment

## Part A: Install Docker

### Option 1: Inside your Ubuntu Linux VM (Docker Engine)
```bash
# Official Docker convenience script for Ubuntu/Debian
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh

# Allow your user to run docker without sudo
sudo usermod -aG docker $USER
newgrp docker

# Verify installation
docker version
docker run --rm hello-world
```

### Option 2: Directly on macOS
- Install **Docker Desktop** (`brew install --cask docker`) or **OrbStack** (`brew install --cask orbstack`), then open the app.

---

## Part B: Understand the Basic Docker Workflow

1. **Pull** an existing image: `docker pull alpine:latest`
2. **Build** your own image from a `Dockerfile`: `docker build -t lab-web-app:v1 .`
3. **Run** a container from that image: `docker run -d --name lab-app -p 8080:8080 lab-web-app:v1`
4. **Inspect** logs, processes, ports, and networking (`docker logs`, `docker ps`, `docker port`, `docker inspect`).
5. **Clean up** when done: `docker stop lab-app && docker rm lab-app`

---

## Part C: Build & Run This Repository's Image

From the root of `Lab Work`:

```bash
# Build the image
docker build -t lab-web-app:v1 .

# List local images
docker images
```

Run the container in detached mode (`-d`), mapping host port `8080` to container port `8080`:

```bash
docker run -d --name lab-app -p 8080:8080 lab-web-app:v1
```

---

## Part D: Explore Ports, Logs, and Container Networking

### 1. Ports
```bash
docker ps                        # Shows 0.0.0.0:8080->8080/tcp
docker port lab-app              # Shows port bindings for the container
curl -s http://localhost:8080/info
```

Try mapping a *different* host port (e.g., `9090`) to the same container port `8080`:
```bash
docker run -d --name lab-app-2 -p 9090:8080 lab-web-app:v1
curl -s http://localhost:9090/health
```

### 2. Logs & Live Shell
```bash
docker logs lab-app              # Print stdout/stderr from the container
docker logs -f lab-app           # Stream logs live (Ctrl+C to stop)
docker exec -it lab-app sh       # Open a shell inside the running container
# Inside the container:
whoami                           # Should print "appuser" (non-root)
ps aux                           # See PID 1 running python app/server.py
exit
```

### 3. Container Networking (Bridge & DNS)
Containers on the default `bridge` network can reach each other by IP, whereas containers on a **user-defined bridge network** get automatic **DNS resolution by container name**:

```bash
# Create a custom bridge network
docker network create lab-net

# Attach lab-app (or run a fresh one) on lab-net
docker rm -f lab-app lab-app-2
docker run -d --name lab-app --network lab-net -p 8080:8080 lab-web-app:v1

# Launch a temporary curl container on the SAME network and resolve "lab-app" by name!
docker run --rm --network lab-net curlimages/curl -s http://lab-app:8080/info

# Inspect the network to see attached containers and their IPs
docker network inspect lab-net
```

Notice in the `/info` JSON that `client_ip` is the curl container's IP on `lab-net` (e.g. `172.18.0.3`), and `hostname` is the container ID of `lab-app`.

Clean up:
```bash
docker rm -f lab-app
docker network rm lab-net
```

---

## Part E: How the Same Container Can Be Deployed on a Cloud Platform

Because `Dockerfile` packages the runtime (`python:3.12-slim`), application code (`app/server.py`), and startup command (`CMD ["python", "app/server.py"]`) into a portable OCI image—and reads `PORT` from the environment (`PORT = int(os.environ.get("PORT", "8080"))`)—the **exact same image** runs on any container cloud platform:

| Platform | How It Runs Your Container | Port & Health Check | Typical Deploy Flow |
| :--- | :--- | :--- | :--- |
| **Google Cloud Run** | Serverless containers (scales to zero, HTTPS URL included) | Injects `PORT` env var (default `8080`); uses HTTP `/health` | `gcloud run deploy lab-web-app --source . --region us-central1 --allow-unauthenticated` |
| **Render** | Managed Web Service from GitHub repo or Docker image | Auto-detects `Dockerfile`; health check path `/health` | Connect GitHub repo -> Select **Docker** runtime -> Deploy |
| **Fly.io** | Micro-VMs (Firecracker) close to users globally | Maps `internal_port = 8080` in `fly.toml` | `fly launch` (detects `Dockerfile`) -> `fly deploy` |
| **AWS App Runner / ECS Fargate** | Managed container orchestration on AWS | Push image to Amazon ECR, configure port `8080` | `docker build` -> `docker push <ecr-uri>` -> Create service |

### Key Cloud-Readiness Takeaways Already Built Into This Repo
1. **Stateless & `0.0.0.0` binding:** The server binds to `0.0.0.0` (not `127.0.0.1`), which is required for cloud load balancers to route traffic into the container.
2. **Configurable `PORT`:** Reading `os.environ.get("PORT", "8080")` lets platforms like Cloud Run or Render inject their own port seamlessly.
3. **Health endpoint (`/health`) & `HEALTHCHECK`:** Load balancers and orchestrators poll `/health` before sending user traffic to a new container revision.
4. **Logs to `stdout` (`PYTHONUNBUFFERED=1`):** Cloud platforms automatically collect `stdout`/`stderr` into Cloud Logging / CloudWatch / Render Logs without needing log files inside the container.
5. **Non-root user (`appuser`):** Follows container security best practices required by strict cluster policies.

---

## Part F: Cloud Infrastructure Architecture Diagram

```mermaid
flowchart LR
    Dev["Developer (macOS + UTM Ubuntu VM)"] -->|"git push (SSH)"| GH["GitHub Repo (Adarsh-Pandey28/Lab)"]
    GH -->|"Trigger Build (Dockerfile)"| CI["Cloud Build / CI Pipeline"]
    CI -->|"Push OCI Image"| Reg["Container Registry (Artifact Registry / ECR)"]
    Reg -->|"Deploy Revision"| Svc["Managed Container Service (Cloud Run / ECS Fargate / Render)"]

    User["End User / Browser"] -->|"HTTPS :443"| LB["Managed HTTPS Load Balancer"]
    LB -->|"HTTP :8080 (PORT env)"| Svc
    Svc -->|"GET /health"| Probe["Health Check Probe"]
    Svc -->|"stdout / stderr"| Logs["Centralized Cloud Logging"]
```

