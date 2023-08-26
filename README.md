# Model-driven Privacy

## Paper

    Model-driven Privacy
    Anonymous Author(s)
    In: Proc. Priv. Enhancing Technol. 2024(1)

## Artifact materials

This repository is structed as follows:
* `prototypes`:
  * `cs_generator` is the prototype of our model-driven privacy approach targeting C#.
    * `config` stores some global configurations for running the prototype.
    * `models` includes different models of the different domains
      * `ConfMS`: a Conference Management System,
      * `Hipaa`: a Health Record Manager, and
      * `MiniTwitPlus`: a Social Networking Platform.
    * `resources` contains the template that will be used to generate the application.
    * `output` contains the generated applications.
    * `scripts` stores the scripts to run the model-to-code generation.
  * `py_generator` is the prototype of our model-driven privacy approach targeting Python (similar structured as `cs_generator`).
* `case_studies`:
  * `baseline` contains the complete implementation of different applications.
    * `ConfMS-asp`: a Conference Management System (our approach, C#)
    * `ConfMS-flask`: a Conference Management System (our approach, Python#)
    * `hipaa_flask`: a Health Record Manager (our approach, Python)
    * `minitwitplus_flask`: a Social Networking Platform (our approach, Python)
    * `hipaa`: a Health Record Manager ([Jacqueline/Jeeves](https://people.seas.harvard.edu/~chong/pubs/pldi16-jacqueline.pdf), Python)
    * `minitwitplus`: a baseline implementation of a Social Networking Platform (no security/privacy enforcement, Python)
    * `minitwitplus_secured`: a Social Networking Platform (with security/privacy enforcement, implemented manually, Python)
  * `drivers` contains different test drivers for different applications in `baseline`.
    * `baseline_minitwitplus.py` corresponds to `minitwitplus`
    * `flask_hipaa.py` corresponds to `minitwitplus`
    * `flask_secured_minitwitplus.py` corresponds to `minitwitplus_flask`
    * `jacqueline_hipaa` corresponds to `hipaa`
    * `secured_minitwitplus.py` corresponds to `minitwitplus_secured`
  * `output` contains the generated reports from different tests.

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
