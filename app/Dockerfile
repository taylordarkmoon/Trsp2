# Use an official Python runtime as a parent image
FROM python:3.12-slim

# Set the working directory in the container
WORKDIR /code

# Copy the requirements file and install dependencies
# This step is optimized for Docker cache: dependencies change less frequently than code
COPY ./requirements.txt /code/requirements.txt

RUN pip install --no-cache-dir --upgrade -r /code/requirements.txt

# Copy the rest of the application code
COPY . .

# Expose the port the app runs on
EXPOSE 80

# Command to run the application using Uvicorn in "exec form"
# Using the "exec form" is important for correct signal handling and lifespan events
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "80"]