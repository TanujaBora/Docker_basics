from python:3.9-slim

#Set the working directory in the container
WORKDIR /app

#Copy the dependencies file to the working directory
copy requirements.txt .

#Install the dependencies
run pip install --no-cache-dir -r requirements.txt

#Copy the rest of the application code to the working directory
copy . .

CMD ["python", "app.py"]