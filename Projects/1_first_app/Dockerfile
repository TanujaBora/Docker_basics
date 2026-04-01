#Pull base image for python
from python:3.8-slim

#Set the working directory in the container
workdir /app

#Copy the dependencies file to the working directory
copy . /app

#Install the dependencies
CMD ["python", "app.py"]