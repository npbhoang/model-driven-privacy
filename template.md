# Artifact Appendix

Paper title: Model-driven Privacy

Artifacts HotCRP Id: 17

Requested Badge: **Reproducible**

## Description
This artifact contains:
  * Two model-to-code transformations (targeting C# and Python) located in the `prototypes/` directory,
  * The implementations of the case studies (MiniTwit, ConfMS, and Hipaa) in the `case_studies/` directory, and
  * Scripts to reproduce the results of the three experiments in the paper.

### Security/Privacy Issues and Ethical Concerns
This artifact does not raise any security, privacy or ethical concerns.
It is also malware-free.

## Basic Requirements
Docker (version 24.0.5, build ced0996) is used to encapsulate the necessary environment and dependencies.

### Hardware Requirements
No specific hardware requirements are required.
All experiments were run on 11th Gen Intel(R) Core(TM) i5-11300H CPU with 16 GB RAM.

### Software Requirements
No specific software requirements are required.

### Estimated Time and Storage Consumption
#### Estimated Time:
- For creating the image: 8-10 minutes.
- For running the experiments: 6-8 minutes.

#### Storage consumption:
- The artifact submission is 91.4 MB.
- The created Docker image is 2.17 GB.

## Environment

### Accessibility
The artifacts can be downloaded from [Anonymous Github](https://anonymous.4open.science/r/model-driven-privacy-D2E3/artifacts.zip).
For the sake of convenience, one can find in the repository the `artifacts.zip` file that contains the source code of the artifacts.

### Set up the environment

#### 1. Install Docker

If Docker is not already installed on your system, 
you can download and install it from the official [Docker website](https://www.docker.com/).

#### 2. Create the Docker Image

In the main directory of the artifacts (where the `Dockerfile` is located), 
run the following command to create the Docker image that corresponds to our artifact:
```bash
docker build -t your-image-name .
```
Replace `your-image-name` with a name of your choice for the image.

#### 3. Run Experiments

Run the created Docker image by the following command:
```bash
docker run  -p 5000:5000 -it --rm your-image-name 
```
This creates a container from the specified image and starts it.

Note: `-p 5000:5000` binds the container's port to the host's port. Reconfigure the host's port number
if you want to use another port.

The artifacts are located in the folder `app` of the container. 
For more information about the structure of the repository artifacts, please review the README.md located in the same folder.

### Testing the Environment
There are no explicit test cases for running the artifacts.

## Artifact Evaluation

### Main Results and Claims

#### Main Result 1: Generality
We demonstrate that our approach generalizes across different implementation technologies 
and application domains.

This corresponds to the research question (RQ) 1 in the paper (Section 8).
We answer the question in Section 8.2.
In particular, we show support for different application domains by implementing 
three different case study applications (Section 8.1).
We also show the support for different technologies by providing two model
transformations (Section 7): one for Python/Flask and one for C#/ASP.NET.

#### Main Result 2: Development effort
We show that our approach approach requires less development 
effort in terms of lines of code (LoC) needed to be written by the developers.

Specifically we compare LoC needed to implement ConfMS case study 
using our tool (both in Python and C#) 
and manually (Table 2)."

This corresponds to the RQ2 in the paper (Section 8). We answer
the research question in Section 8.3 in the paper.

#### Main Result 3: Runtime overhead and scalability
We demonstrate the overhead that our approach incurs, as well as 
its performance when subjected to an increasing workload.

This corresponds to the RQ3, which we address in Section 8.4 in the 
paper.

### Experiments

#### Experiment 1: Generality
This experiment supports the Main Result 1 (Generality).
All the case studies listed in Table 1 in the paper can be found in the `case_studies/` directory.
ConfMS case study is additionally implemented in C#/ASP.NET.

We encourage the reviewer to inspect the implementations and 
test our model transformations. 

For the latter, in the `py_generator/scripts` directory execute: 

```bash
 ./run.sh ConfMS
```

This will generate the ConfMS application in the `py_generator/output` directory. 

To run the application, simple change the directory to `py_generator/output` and execute:

```bash
flask --app app.py run --host=0.0.0.0
```

To access the application open 

http://127.0.0.1:5000/

You will see the three entrypoints of the application:
- publish
- assignReviewer
- recommendPapers
and the (automatically generated) privacy policy.
You could consent/revoke consent for each declared purpose in the privacy policy.

Each entrypoint requires registering and logging in. If you create an account and
log in, you can exercise the entrypoints. Each would state that it needs to be 
implemented:

```
TODO: Implement the method stub
```

If you open the `output/ConfMS/app.py` file and modify publish entrypoint
by replacing line 127 the line with

```python
username = current_user.name
```

and then stop (Ctrl+c) and start the application by navigating to 
`output/ConfMS` directory and running 

```bash
flask --app app.py run --host=0.0.0.0
```
In case you have not consented to the second declared purpose in 
the privacy policy, navigating to the publish entrypoint reveals 
that the action of reading a name of the researcher has been 
prevented by the privacy enforcement mechanism.

(You can navigate to the privacy policy, consent and re-try running
the publish entrypoint)

Note: If you decide to generate the same application from scratch, remember to clear the browser's cache as the browser would attempt to access the application using the authentication cookie from the previous session, which cause some internal server error.

#### Experiment 2: Development effort
This experiment supports the Main Result 2 (Development effort).

The experiment report can be reproduced by running the following command in the created Docker container.

```bash
./experiment2.sh
```

The resulting PDF files will be generated in the main directory of the container.

The file `experiment2.pdf` contains the report for this experiment, which corresponds to `Table 2: Number of LoC of the ConfMS` in the paper.

#### Experiment 3: Runtime overhead and scalability
This experiment supports the Main Result 3 (Runtime overhead and scalability).

The experiment report can be reproduced by the following two steps:

##### First step, run the experiment for the Hipaa application implemented by Jacqueline in Django framework.
To do so, first open a terminal inside the container and run 
```
./hipaa-server.sh
```
Once the server is up, open another container terminal and run
```
./hipaa-client.sh
```
The result of this experiment will be stored and used in the second step.

Note: Running this experiment may take some time (3-5 minutes) 
and one can ignore the LaTex complilation error at the end of the test in the client terminal.

##### Second step, run the following command in the created Docker container.
```
./experiment3.sh
```
This would run the experiment for the other applications implemented in Flask.

The resulting PDF files will be generated in the main directory of the container.

The files `experiment3a.pdf` and `experiment3b.pdf` contain the report for this experiment, which correspond 
to `Figure 5: Performance of different MiniTwit implementations` and `Figure 6: Performance of different Hipaa implementations`, respectively.

## Limitations
Our artifact does not include an OCL evaluator. We believe that this is an orthogonal 
concern. Therefore, all OCL expressions written in our models have been manually 
translated to lambda expressions that evaluate to a Boolean.

Due to minor modification of the artifact before the submission the LoC numbers
reported in the paper may not exactly match the outcome of the experiments. 
Nevertheless, the obtained numbers should lead the reviewer to draw the same conclusions
as we have in Section 8.

We plan to synchronize the numbers in the final version of the paper.