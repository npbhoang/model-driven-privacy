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
COPY hipaa-server.sh /app/
COPY hipaa-client.sh /app/
COPY experiment2.sh /app/
COPY experiment3.sh /app/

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

RUN sed -i -e 's/\r$//' /app/experiment2.sh
RUN chmod +x /app/experiment2.sh

RUN sed -i -e 's/\r$//' /app/hipaa-server.sh
RUN chmod +x /app/hipaa-server.sh

RUN sed -i -e 's/\r$//' /app/hipaa-client.sh
RUN chmod +x /app/hipaa-client.sh

RUN sed -i -e 's/\r$//' /app/experiment3.sh
RUN chmod +x /app/experiment3.sh