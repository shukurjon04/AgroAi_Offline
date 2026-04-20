FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    postgresql-client \
    && rm -rf /var/lib/apt/lists/*

# Upgrade pip and install wheel for faster builds
RUN pip install --upgrade pip setuptools wheel

# Copy requirements
COPY requirements.txt .

# Install packages in batches with aggressive timeout settings
# First: Install numpy first with specific version (must be <2.0 for TensorFlow compatibility)
RUN pip install --no-cache-dir --timeout=1000 --retries=10 "numpy>=1.23.0,<2.0.0"

# Second: Install TensorFlow (will use the numpy we just installed)
RUN pip install --no-cache-dir --timeout=5000 --retries=15 "tensorflow==2.16.1" || \
    pip install --no-cache-dir --timeout=10000 --retries=30 "tensorflow==2.16.1"

# Second: Install other ML packages
RUN pip install --no-cache-dir --timeout=3000 --retries=10 pandas scikit-learn || \
    pip install --no-cache-dir --timeout=5000 --retries=20 pandas scikit-learn

# Third: Install lightweight packages
RUN pip install --no-cache-dir \
    --timeout=300 \
    --retries=5 \
    fastapi uvicorn python-multipart python-jose passlib bcrypt sqlalchemy psycopg2-binary alembic pydantic pydantic-settings python-dotenv requests email-validator joblib tqdm

# Fourth: Install remaining packages
RUN pip install --no-cache-dir --timeout=2000 --retries=10 pillow opencv-python-headless

# Fifth: Force reinstall numpy<2.0 to fix opencv's numpy 2.x installation
RUN pip install --no-cache-dir --force-reinstall "numpy>=1.23.0,<2.0.0"

COPY . .

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
