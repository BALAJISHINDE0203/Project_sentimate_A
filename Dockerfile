# Use Python image
FROM python:3.10

# Set working directory
WORKDIR /app

# Copy requirements first to use Docker cache
COPY requirement.txt requirement.txt

# Install dependencies
RUN pip install --no-cache-dir -r requirement.txt

# Copy entire project
COPY . .

# Expose port (Flask default)
EXPOSE 5000

# Run your Flask app
CMD ["python", "app.py"]
