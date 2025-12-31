FROM python:3.11-slim               
# Use a minimal Python image

WORKDIR /app                      
# Set working directory inside container

COPY requirements.txt .           
# Copy requirements first (caching)

RUN pip install --no-cache-dir -r requirements.txt \
    && pip install gunicorn "uvicorn[standard]"  
# Install packages and Gunicorn/Uvicorn

COPY . .                          
# Copy all app code into container

CMD ["gunicorn", "-k", "uvicorn.workers.UvicornWorker", "app:app", "-b", "0.0.0.0:8000", "--workers", "4"] 
