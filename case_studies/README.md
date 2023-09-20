# Model-driven Privacy

## Paper

    Model-driven Privacy
    Anonymous Author(s)
    In: Proc. Priv. Enhancing Technol. 2024(1)

## Case studies materials

This folder is structed as follows:
  * `baseline` contains the implementation of different applications.
    * `ConfMS-asp`: a Conference Management System (C#/ASP.NET). In this application, we use the models defined in `prototypes/cs_generator/models/ConfMS` to generate a C#/ASP.NET application then implement manually the application code, including code to create a new manuscript, assign reviewers, and recommend papers.
    * `ConfMS-flask`: a Conference Management System (Python/Flask). In this application, we use the models defined in `prototypes/py_generator/models/ConfMS` to generate a Python/Flask application then implement manually the application code, including code to create a new manuscript, assign reviewers, and recommend papers.
    * `hipaa`: a Health Record Manager, cloned from [Jacqueline/Jeeves](https://github.com/jeanqasaur/jeeves/tree/master/demo/hipaa).
    * `hipaa_flask`: a Health Record Manager (Python/Flask). In this application, we use the models defined in `prototypes/py_generator/models/Hipaa` to generate a Python/Flask application then implement manually the application code to view the index of a user (since this is the API that we evaluate).
    * `minitwitplus`: a baseline Python/Flask implementation of a Social Networking Platform, cloned from [MiniTwit](https://github.com/Viasat/minitwit) with a new advertisements feature.
    * `minitwitplus_secured`: a Social Networking Platform. This version is based on the `minitwitplus`, with security and privacy enforcement implemented manually.
    * `minitwitplus_flask`: a Social Networking Platform. In this application, we use the models defined in `prototypes/py_generator/models/MinitwitPlus` to generate a Python/Flask application then implement manually the application code.
  * `drivers` contains different test drivers for different applications in `baseline`.
    * `baseline_minitwitplus.py` corresponds to `minitwitplus`
    * `flask_hipaa.py` corresponds to `minitwitplus`
    * `flask_secured_minitwitplus.py` corresponds to `minitwitplus_flask`
    * `jacqueline_hipaa.py` corresponds to `hipaa`
    * `secured_minitwitplus.py` corresponds to `minitwitplus_secured`
  * `output` contains the generated reports from different tests.