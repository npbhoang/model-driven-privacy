# Model-driven Privacy

## Paper

    Model-driven Privacy
    Anonymous Author(s)
    In: Proc. Priv. Enhancing Technol. 2024(1)

## Artifact materials

This repository is structed as follows:
* `prototypes`: contains the transformation to C# and Python code.
* `case_studies`: contains different case studies that are used in the experiments of the Evaluation section.

More detail description is located in the `prototypes` and `case_studies` folder.

## Usage

### For running the prototypes in `prototypes`:

#### For C#:
From the main directory, 
```
cd prototypes/prototypes/cs_generator/scripts
./run.sh project-name
```
where `project-name` must also be a `models` sub-directory contains the required three models (data, security and privacy model).

To run the project, from the main directory,
```
cd prototypes/prototypes/cs_generator/output/project-name
dotnet run
```

#### For Python:
From the main directory, 
```
cd prototypes/prototypes/py_generator/scripts
./run.sh project-name
```
where `project-name` must also be a `models` sub-directory contains the required three models (data, security and privacy model).

To run the project, from the main directory,
```
cd prototypes/prototypes/py_generator/output/project-name
flask --app app.py run --host=0.0.0.0
```

### For running the tests in `case_studies`:
From the main directory, 
```
cd case_studies/
python3 scripts.py i
```
where `i` is the experiment number (i.e., `2` for Experiment 2, `3` for Experiment 3).