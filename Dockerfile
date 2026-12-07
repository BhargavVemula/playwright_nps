# Use the official Microsoft Playwright Python base image
FROM ://microsoft.com

# Set the working directory inside the container
WORKDIR /app

# Copy the requirements file and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Create a folder inside the container for downloads
RUN mkdir -p /app/downloads

# Copy the automation script into the container
COPY automation_script.py .

# Run the python script
CMD ["python", "automation_script.py"]
