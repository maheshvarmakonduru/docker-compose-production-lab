# Docker Compose Production-Style Application Lab

A production-style, multi-container application demonstrating practical DevOps and platform engineering practices using Docker, Docker Compose, Python, PostgreSQL, Nginx, and GitHub Actions.

This project is a hands-on engineering lab covering application containerization, dependency management, service communication, automated testing, health checks, persistent storage, resource management, container security, and image vulnerability scanning.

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
| Poetry | Dependency and project management |
| PostgreSQL | Relational database |
| Nginx | Reverse proxy |
| Pytest | Automated testing |
| Ruff | Python linting and formatting |
| Mypy | Static type checking |
| GitHub Actions | CI automation |
| Trivy | Container image vulnerability scanning |
| Git and GitHub | Version control and source management |

## Project Structure

```text
compose-lab/
├── src/
│   └── compose_lab_backend/
│       ├── __init__.py
│       ├── database.py
│       ├── handlers.py
│       └── main.py
├── tests/
├── nginx/
│   └── default.conf
├── .github/
│   ├── actions/
│   │   └── trivy-scan/
│   └── workflows/
│       └── docker-compose-ci.yml
├── Dockerfile
├── compose.yaml
├── pyproject.toml
├── poetry.lock
├── .dockerignore
├── .gitignore
└── README.md
```

## Services

### 1. Python Backend

- Modular Python application under `src/compose_lab_backend/`.
- Runs on port 8080 inside the container.
- Uses Psycopg to communicate with PostgreSQL.
- Provides `/health` and `/employees` endpoints.
- Runs as a dedicated non-root application user.
- Uses production dependencies installed from the Poetry lockfile.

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

## Python Dependency Management

This project uses Poetry to manage application dependencies through pyproject.toml and poetry.lock.

- `pyproject.toml` defines project metadata, dependencies, and development tools.
- `poetry.lock` records the resolved dependency versions.
- Development dependencies include Ruff, Pytest, pytest-cov, Mypy, and pre-commit.
- The Docker builder installs only production dependencies using:

```bash
poetry install --only main --no-root
```

The runtime image receives the installed virtual environment and application source code, without requiring Poetry or development dependencies.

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

Expected response:

```json
{
  "status": "healthy",
  "database": "connected"
}
```

### 6. Test the application endpoint

```bash
curl -i http://localhost:8087/employees
```

### 7. View application logs

```bash
docker compose logs -f
```

## CI and Code Quality

GitHub Actions automates the Python quality checks and Docker image validation.

The workflow includes:

- Installing the project dependencies with Poetry.
- Running Ruff lint checks.
- Checking Python formatting.
- Running Mypy static type checks.
- Running Pytest with coverage reporting.
- Validating the Docker Compose configuration.
- Building the backend Docker image.
- Scanning the image with Trivy for HIGH and CRITICAL vulnerabilities.

## Engineering Practices Demonstrated

### Containerization

- Multi-stage Docker builds.
- Poetry-based dependency installation.
- Docker build context optimization using `.dockerignore`.
- Production and development dependency separation.

### Container Security

- Non-root application user.
- Pinned Python base image by digest.
- Reduced runtime image contents.
- Container image vulnerability scanning using Trivy.
- Environment file exclusion through `.gitignore` and `.dockerignore`.

### Application Reliability

- Docker health checks.
- Service dependency management.
- Restart policies.
- PostgreSQL health monitoring.
- Database-aware application health endpoint.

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

- Publish the backend image to Amazon ECR.
- Provision infrastructure using Terraform.
- Deploy the application to Kubernetes on Amazon EKS.
- Implement GitOps deployment using Argo CD.
- Add monitoring and alerting using Prometheus and Grafana.
- Expand integration and failure-recovery testing.

## Learning Objectives

This project demonstrates hands-on experience with containerization, multi-container application deployment, Python dependency management, automated testing, Docker networking, persistent storage, security practices, health monitoring, and troubleshooting.

It is part of a broader Cloud, DevOps, SRE, and Platform Engineering portfolio.

---

**Author:** Mahesh Varma Konduru

**GitHub:** https://github.com/mvarmakonduru

**Repository:** https://github.com/maheshvarmakonduru/docker-compose-production-lab
