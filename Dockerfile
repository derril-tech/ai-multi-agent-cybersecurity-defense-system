# Multi-stage Dockerfile for SentinelMesh AI
# Stage 1: Frontend Build
FROM node:18-alpine AS frontend-builder

WORKDIR /app/frontend

# Copy frontend package files
COPY apps/web/package*.json ./
RUN npm ci --only=production

# Copy frontend source code
COPY apps/web/ ./

# Build frontend for production
RUN npm run build

# Stage 2: Backend Build
FROM python:3.11-slim AS backend-builder

WORKDIR /app/backend

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Copy backend requirements
COPY apps/api/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy backend source code
COPY apps/api/ ./

# Stage 3: Production Image
FROM python:3.11-slim AS production

# Install runtime dependencies
RUN apt-get update && apt-get install -y \
    libpq5 \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Create non-root user
RUN useradd --create-home --shell /bin/bash sentinelmesh

# Set working directory
WORKDIR /app

# Copy Python dependencies from builder
COPY --from=backend-builder /usr/local/lib/python3.11/site-packages /usr/local/lib/python3.11/site-packages
COPY --from=backend-builder /usr/local/bin /usr/local/bin

# Copy backend application
COPY --from=backend-builder /app/backend /app/backend

# Copy frontend build
COPY --from=frontend-builder /app/frontend/.next /app/frontend/.next
COPY --from=frontend-builder /app/frontend/public /app/frontend/public
COPY --from=frontend-builder /app/frontend/package.json /app/frontend/package.json

# Install frontend runtime dependencies
WORKDIR /app/frontend
RUN npm ci --only=production

# Switch back to app directory
WORKDIR /app

# Copy configuration files
COPY docker-entrypoint.sh /usr/local/bin/
COPY scripts/ /app/scripts/

# Set permissions
RUN chmod +x /usr/local/bin/docker-entrypoint.sh
RUN chown -R sentinelmesh:sentinelmesh /app

# Switch to non-root user
USER sentinelmesh

# Expose ports
EXPOSE 8000 3000

# Health check
HEALTHCHECK --interval=30s --timeout=30s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8000/health || exit 1

# Set environment variables
ENV PYTHONPATH=/app/backend
ENV NODE_ENV=production

# Entry point
ENTRYPOINT ["docker-entrypoint.sh"]
