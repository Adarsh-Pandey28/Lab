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

## Concepts Learned

- **Linux Virtualization & Sysadmin:** Running Ubuntu (`aarch64`) inside a UTM VM isolates the Linux kernel and userland from macOS, enabling standard Linux administration (`uname`, `free`, `df`, `chmod`, `ps`, `systemd`, `apt`, and user/group permissions).
- **Networking & DNS Diagnostics:** `ip addr` and `ip route` inspect interfaces and default gateways; `ping` verifies ICMP reachability and RTT; `nslookup` traces DNS resolution (including systemd-resolved `127.0.0.53`); `curl` inspects HTTP headers and response payloads; and `ss` lists active listening sockets.
- **Docker Images vs. Containers:** A `Dockerfile` defines a reproducible, layered, non-root OCI image (`lab-web-app:v1`), while `docker run` instantiates an isolated container process (`PID 1`) with its own filesystem, hostname, and network namespace.
- **Container Ports, Logs & DNS:** `-p 8080:8080` forwards host traffic into the container's `0.0.0.0:8080` listener, `docker logs` reads `stdout`/`stderr` directly, and user-defined bridge networks (`lab-net`) provide built-in DNS resolution by container name (`http://lab-app:8080`).
- **Cloud Portability:** Because the container is stateless, binds to `0.0.0.0`, reads `PORT` from the environment, exposes `/health`, and logs to `stdout`, the exact same image can be deployed to Cloud Run, Render, Fly.io, or AWS ECS Fargate without code changes.

## Submission Checklist

- **GitHub Repository:** `https://github.com/Adarsh-Pandey28/Lab`
- **Dockerfile & App Source:** [Dockerfile](Dockerfile), [app/server.py](app/server.py)
- **Linux & Networking Notes:** [docs/01-linux-vm-and-sysadmin.md](docs/01-linux-vm-and-sysadmin.md), [docs/02-networking-lab.md](docs/02-networking-lab.md), [docs/lab-results.md](docs/lab-results.md)
- **Cloud Architecture Diagram:** [docs/03-docker-and-cloud.md#part-f-cloud-infrastructure-architecture-diagram](docs/03-docker-and-cloud.md#part-f-cloud-infrastructure-architecture-diagram)

