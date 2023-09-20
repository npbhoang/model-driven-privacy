# Use the official Ubuntu image as the base image
FROM ubuntu:22.04

# Set the working directory inside the container
WORKDIR /app

# Install Python, pip, and other necessary tools
RUN apt-get update && apt-get install -y dotnet-sdk-7.0 cloc texlive 

# Copy the Python scripts and any necessary files to the container
COPY prototypes /app/prototypes
COPY case_studies /app/case_studies
COPY experiment1.py /app/
COPY experiment2.py /app/
COPY experiment3.py /app/
COPY requirements2.txt /app/
COPY requirements3.txt /app/
COPY template.tex /app/
COPY experiments.sh /app/

# Install Python dependencies
RUN apt-get update -y
RUN apt-get install -y python2.7 python2.7-dev python-pip
RUN pip2 install --no-cache-dir -r requirements2.txt

RUN apt-get install -y python3 python3-pip python3.10-venv
RUN pip3 install --no-cache-dir -r requirements3.txt

RUN sed -i -e 's/\r$//' /app/prototypes/cs_generator/scripts/run.sh
RUN chmod +x /app/prototypes/cs_generator/scripts/run.sh

RUN sed -i -e 's/\r$//' /app/prototypes/py_generator/scripts/run.sh
RUN chmod +x /app/prototypes/py_generator/scripts/run.sh

RUN sed -i -e 's/\r$//' /app/experiments.sh
RUN chmod +x /app/experiments.sh