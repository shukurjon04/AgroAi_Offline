#!/bin/bash

echo "========================================"
echo "AgroAI Pro - Docker Build with Retry"
echo "========================================"
echo ""

echo "Building backend image (this may take 10-15 minutes)..."
echo ""

# Function to build with retry
build_with_retry() {
    local service=$1
    local max_attempts=3
    local attempt=1
    
    while [ $attempt -le $max_attempts ]; do
        echo "Attempt $attempt of $max_attempts for $service..."
        docker-compose build $service
        
        if [ $? -eq 0 ]; then
            echo "$service built successfully!"
            return 0
        else
            echo "$service build failed."
            if [ $attempt -lt $max_attempts ]; then
                echo "Retrying in 5 seconds..."
                sleep 5
            fi
        fi
        
        attempt=$((attempt + 1))
    done
    
    echo "Failed to build $service after $max_attempts attempts"
    return 1
}

# Build backend with retry
build_with_retry backend
if [ $? -ne 0 ]; then
    echo "Backend build failed after all retries. Please check your internet connection."
    exit 1
fi

echo ""
echo "Building frontend image..."
build_with_retry frontend
if [ $? -ne 0 ]; then
    echo "Frontend build failed. You can try running it manually."
fi

echo ""
echo "========================================"
echo "Build Complete!"
echo "========================================"
echo ""
echo "Starting containers..."
docker-compose up -d

echo ""
echo "Containers started!"
echo "Visit http://localhost to access the application"
echo ""
