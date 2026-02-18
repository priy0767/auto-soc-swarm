# Use Python 3.11 (The one that works for us)
FROM python:3.11

# Set up the user (Hugging Face requires a specific user ID usually, but root is fine for Docker spaces)
WORKDIR /code

# Copy requirements and install them
COPY ./requirements.txt /code/requirements.txt
RUN pip install --no-cache-dir --upgrade -r /code/requirements.txt

# Copy all your code into the container
COPY . /code

# Create a writable directory for Chainlit logic
RUN mkdir -p /.chainlit && chmod 777 /.chainlit

# Run the app on port 7860 (Standard for Hugging Face)
CMD ["chainlit", "run", "main.py", "--host", "0.0.0.0", "--port", "7860"]