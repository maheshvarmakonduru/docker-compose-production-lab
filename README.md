# Docker Compose Production-Style Application Lab

A multi-container application demonstrating practical DevOps engineering practices using Docker, Docker Compose, Python, PostgreSQL, and Nginx.

This project was built as a hands-on engineering lab to explore containerization, service communication, application health checks, persistent storage, resource management, security hardening, and container image vulnerability scanning.

## Architecture

```text
                 Client
                   |
                   v
              Nginx Proxy
               Port 8087
                   |
                   v
             Python Backend
               Port 8080
                   |
                   v
              PostgreSQL
               Port 5432
                   |
                   v
             Persistent Volume
```

### Application flow

1. Client sends an HTTP request to Nginx.
2. Nginx forwards the request to the Python backend.
3. The backend communicates with PostgreSQL.
4. PostgreSQL stores application data in a persistent Docker volume.
5. The backend returns the response through Nginx.

## Technology Stack

| Technology | Purpose |
|---|---|
| Docker | Application containerization |
| Docker Compose | Multi-container orchestration |
| Python | Backend application |
| PostgreSQL | Relational database |
| Nginx | Reverse proxy |
| Linux | Container host environment |
| Trivy | Container image vulnerability scanning |
| Git and GitHub | Version control and source management |

## Project Structure

```text
compose-lab/
├── app/
│   └── app.py
├── nginx/
│   └── default.conf
├── Dockerfile
├── compose.yaml
├── requirements.txt
├── .dockerignore
├── .gitignore
└── README.md
```

## Services

### 1. Backend

- Python application running inside a Docker container.
- Exposes application endpoints on port 8080 internally.
- Includes an application health endpoint.
- Connects to PostgreSQL.

### 2. PostgreSQL

- Uses PostgreSQL 17.
- Stores database data in a named Docker volume.
- Includes a database health check.
- Database credentials are supplied through environment configuration.

### 3. Nginx

- Acts as a reverse proxy.
- Accepts incoming traffic on host port 8087.
- Forwards requests to the backend service.
- Uses a custom Nginx configuration.

## Getting Started

### Prerequisites

- Linux environment
- Docker Engine
- Docker Compose plugin

Verify installations:

```bash
docker --version
docker compose version
```

### 1. Clone the repository

```bash
git clone git@github.com:maheshvarmakonduru/docker-compose-production-lab.git

cd docker-compose-production-lab
```

### 2. Configure environment variables

Create a `.env` file using the variables required by `compose.yaml`.

Example:

```env
POSTGRES_DB=devopsdb
POSTGRES_USER=devops
POSTGRES_PASSWORD=CHANGE_ME_TO_A_STRONG_PASSWORD
```

Never commit `.env` files or real credentials to GitHub.

### 3. Start the application

```bash
docker compose up -d --build
```

### 4. Verify running containers

```bash
docker compose ps
```

### 5. Check application health

```bash
curl -i http://localhost:8087/health
```

### 6. Test the application endpoint

```bash
curl -i http://localhost:8087/employees
```

### 7. View application logs

```bash
docker compose logs -f
```

## Engineering Practices Demonstrated

### Containerization

- Custom Dockerfile for the Python application.
- Multi-stage image build.
- Image tagging and version management.
- Docker build context optimization using `.dockerignore`.

### Container Security

- Non-root application user.
- Read-only secret file mounts in Docker labs.
- Environment file exclusion through `.gitignore`.
- Container image vulnerability scanning using Trivy.
- Review of operating system package vulnerabilities.

### Application Reliability

- Docker health checks.
- Service dependency management.
- Restart policies.
- PostgreSQL health monitoring.
- Application health endpoint.

### Networking and Storage

- Container-to-container communication.
- Docker bridge networking.
- Nginx reverse proxy.
- PostgreSQL persistent named volume.
- Bind mounts and Docker volumes.

### Resource Management

- CPU and memory limits.
- Container resource inspection.
- Investigation of memory pressure and OOM behavior.

## Useful Docker Commands

```bash
# Start services
docker compose up -d

# Stop services
docker compose stop

# Start stopped services
docker compose start

# View running services
docker compose ps

# View logs
docker compose logs -f

# Inspect service configuration
docker compose config

# Rebuild application image
docker compose build

# Restart services
docker compose restart
```

**Note:** `docker compose down -v` removes named volumes and can permanently delete database data. Use it only when intentionally resetting the lab.

## Future Improvements

- Automated CI/CD using GitHub Actions.
- Automated Python unit and integration testing.
- Docker image publishing to Amazon ECR.
- Infrastructure provisioning using Terraform.
- Kubernetes deployment on Amazon EKS.
- GitOps deployment using Argo CD.
- Monitoring and alerting using Prometheus and Grafana.

## Learning Objectives

This project demonstrates hands-on experience with containerization, multi-container application deployment, Docker networking, persistent storage, security practices, health monitoring, and troubleshooting.

It is part of a broader Cloud, DevOps, SRE, and Platform Engineering portfolio.

---

**Author:** Mahesh Varma Konduru

**GitHub:** https://github.com/mvarmakonduru

**Repository:** https://github.com/maheshvarmakonduru/docker-compose-production-lab
