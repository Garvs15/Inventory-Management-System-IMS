# Use the Official Python image
FROM python:3.12-slim

# SET THE ENVIRONMENT VARIABLES
ENV PYTHONDONTWRITEPYTHONCODE 1
ENV PYTHONUNBUFFERED 1

# SET WORKING DIRECTORY
WORKDIR /sales-and-inventory-management

COPY requirements.txt .

# Install dependencies
RUN apt-get update && apt-get install -y build-essential libffi-dev && \
    pip install --no-cache-dir -r requirements.txt

# Install Python packages
RUN pip install --upgrade pip
RUN pip install -r requirements.txt

# Copy project files
COPY . /sales-and-inventory-management

# Expose port
EXPOSE 8001

# Run Django server
CMD ["python", "manage.py", "runserver", "0.0.0.0:8001"]