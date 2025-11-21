# Use the slim version for a small image size
FROM python:3.11-slim

# Set the working directory inside the container
WORKDIR /app

# Copy requirements first to leverage Docker cache
COPY requirements.txt .

# Install dependencies
# --no-cache-dir keeps the image smaller
RUN pip install --no-cache-dir -r requirements.txt

# Copy all our python scripts into the container
COPY . .

# We don't set a default CMD here because we will
# override it in docker-compose.yml for each container.