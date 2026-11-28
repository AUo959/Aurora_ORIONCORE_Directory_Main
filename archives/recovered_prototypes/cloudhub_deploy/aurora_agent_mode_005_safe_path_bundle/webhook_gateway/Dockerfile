# webhook_gateway/Dockerfile
#
# Build a container image for the Aurora webhook gateway.  The gateway
# verifies GitHub webhook signatures and forwards events to the MCP
# façade.  See README.md for deployment instructions.

FROM python:3.11-slim

WORKDIR /app

# Copy requirements and install them
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy source code into the container
COPY main.py .

# Expose the port used by the gateway
EXPOSE 8080

# Environment variables to be configured at runtime.  These default
# values are placeholders and should be overridden.  See main.py for
# details.
ENV GH_WEBHOOK_SECRET=""
ENV GH_TOKEN=""
ENV AURORA_MCP_URL=""
ENV ORION_JWT=""

# Start the FastAPI application using Uvicorn
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8080"]