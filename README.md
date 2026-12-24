# Linux, Networking, Docker & Cloud Lab

A self-contained lab repository covering Linux VM setup, system administration, networking diagnostics, Docker image building, container networking, GitHub publishing, and cloud deployment.

## Repository Structure

```text
.
├── app/
│   └── server.py                  # Minimal Python HTTP server (/, /health, /info)
├── docs/
│   ├── 01-linux-vm-and-sysadmin.md # Task 1 & 2: VM setup + Linux sysadmin commands
│   ├── 02-networking-lab.md       # Task 3: ping, curl, ip, nslookup, ss
│   └── 03-docker-and-cloud.md     # Task 4, 5, 6 & 8: Docker workflow + cloud deployment
├── Dockerfile                     # Non-root Python 3.12-slim image with HEALTHCHECK
├── .dockerignore
├── .gitignore
└── README.md
```

## Lab Checklist

1. **Set up a Linux environment (VM / WSL):** See [docs/01-linux-vm-and-sysadmin.md](docs/01-linux-vm-and-sysadmin.md).
2. **Practise Linux commands & basic system administration:** See [docs/01-linux-vm-and-sysadmin.md](docs/01-linux-vm-and-sysadmin.md).
3. **Explore networking (`ping`, `curl`, `ip`, `nslookup`):** See [docs/02-networking-lab.md](docs/02-networking-lab.md).
4. **Install Docker & understand its workflow:** See [docs/03-docker-and-cloud.md](docs/03-docker-and-cloud.md).
5. **Build a Docker image using `Dockerfile`:**
   ```bash
   docker build -t lab-web-app:v1 .
   ```
6. **Run a container and explore its ports, logs, and networking:**
   ```bash
   docker run -d --name lab-app -p 8080:8080 lab-web-app:v1
   curl -s http://localhost:8080/info
   docker logs lab-app
   ```
   Full networking exercises (custom bridge network + container DNS) are in [docs/03-docker-and-cloud.md](docs/03-docker-and-cloud.md).
7. **Push your work to a GitHub repository:**
   ```bash
   git status
   git add .
   git commit -m "Complete Linux, networking, and Docker lab"
   # Create a new empty repository on GitHub (e.g. linux-docker-lab), then:
   git branch -M main
   git remote add origin https://github.com/<your-username>/linux-docker-lab.git
   git push -u origin main
   ```
8. **Explore how the same container could be deployed on a cloud platform:** See [docs/03-docker-and-cloud.md#part-e-how-the-same-container-can-be-deployed-on-a-cloud-platform](docs/03-docker-and-cloud.md#part-e-how-the-same-container-can-be-deployed-on-a-cloud-platform).

## Quick Local Test (Without Docker)

```bash
python3 app/server.py
# In another terminal:
curl -s http://localhost:8080/health
curl -s http://localhost:8080/info
```
