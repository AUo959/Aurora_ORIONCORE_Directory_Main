# mcp_http_facade/Dockerfile
#
# This Dockerfile builds a small container for the MCP HTTP façade.
# The façade exposes a FastAPI server that accepts JSON payloads
# containing MCP tool requests and forwards them to the underlying
# system after verifying anchor, ethics and HALO claims in a JWT.

FROM python:3.11-slim

# Set a working directory
WORKDIR /app

# Copy requirements and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the source code into the image
COPY main.py .

# Expose the default port
EXPOSE 8090

# Define environment variables used by the façade.  These should be
# overridden at runtime when deploying the container.  The JWT secret
# should always be passed via an environment variable rather than
# hard-coded here.
ENV AURORA_API_KEY=""
ENV AURORA_ANCHOR="EOS_SEED_ORION"
ENV AURORA_ETHICS="Picard_Delta_3"
ENV AURORA_HALO="HALO_CONTINUITY_GRAFT_005"
ENV ORION_JWT_SECRET=""
ENV ORION_JWT_REQUIRED="true"

# Run the FastAPI app using Uvicorn.  The application is defined in
# main.py as `app`.  The command can be overridden at runtime if
# required.
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8090"]