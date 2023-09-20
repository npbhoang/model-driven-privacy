# Model-driven Privacy

## Paper

    Model-driven Privacy
    Anonymous Author(s)
    In: Proc. Priv. Enhancing Technol. 2024(1)

## Prototypes materials

This folder is structed as follows:
  * `cs_generator` is the prototype of our model-driven privacy approach targeting C#.
    * `config` stores some global configurations for running the prototype. These configurations are stored in a JSON file. Currently, existing configurations include value related to the values of the Visitor role (i.e., their role name, ID in the GUID format) as well as contact email placeholder for security and privacy problems and concerns.
    * `models` includes different set of models of the different domains
      * `ConfMS`: a Conference Management System,
      * `Hipaa`: a Health Record Manager, and
      * `MiniTwitPlus`: a Social Networking Platform.
    * `resources` contains the templates that will be used to generate C#/ASP.NET application. These templates are written in [Jinja](https://jinja.palletsprojects.com/en/3.1.x/) templating engine.
    * `output` contains the generated applications.
    * `scripts` stores the scripts to run the model-to-code generation.
  * `py_generator` is the prototype of our model-driven privacy approach targeting Python.
    * `models` includes the similar set of models mentioned above.
    * `resources` contains the templates that will be used to generate Python/Flask application. These templates are also written in Jinja.

## Steps to use the prototype

For interested readers who would like to build applications in your own domain, here are the steps to follow:
  * Choose a target technology of your choice, either Python/Flask or C#/ASP.NET. In the former case, one should change directory to `py_generator` folder while in the latter case, one should go to `cs_generator`.
  * In the `models` sub-directory, create a directory with the name of your choice (e.g., `my-domain`) and define following models of your application: data model, security model, and privacy model.
  * In the `scripts` sub-directory, run the bash scripts with your model folder name as an argument (e.g., ./run.sh my-domain). The application will be generated and located in `output` folder.
