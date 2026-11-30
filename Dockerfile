
# Stage 1: Builder
FROM python@sha256:5e2bdb1b0d542d5039cffb8181c65930093949194a65c365dfb1b0fe13a4fa5b AS builder

# Apply OS security updates
USER root
RUN apt-get update && \
    apt-get upgrade -y && \
    rm -rf /var/lib/apt/lists/*

WORKDIR /build

# Create Python virtual environment
RUN python -m venv /opt/venv

ENV PATH="/opt/venv/bin:$PATH"

# Install application dependencies
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt


# Stage 2: Runtime
FROM python@sha256:5e2bdb1b0d542d5039cffb8181c65930093949194a65c365dfb1b0fe13a4fa5b AS runtime

# Apply OS security updates
USER root
RUN apt-get update && \
    apt-get upgrade -y && \
    rm -rf /var/lib/apt/lists/*

WORKDIR /app

ENV PATH="/opt/venv/bin:$PATH"

# Copy dependencies from builder stage
COPY --from=builder /opt/venv /opt/venv

# Create an unprivileged application user
RUN groupadd --system app && \
    useradd --system --gid app --no-create-home \
    --home-dir /app --shell /usr/sbin/nologin app && \
    chown app:app /app

# Copy application with correct ownership
COPY --chown=app:app app/app.py .

# Run as non-root user
USER app:app

EXPOSE 8080

# Application health check
HEALTHCHECK --interval=10s --timeout=3s --start-period=5s --retries=3 \
 CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8080/health', timeout=2)"

CMD ["python", "app.py"]
