# Model-driven Privacy

This repository contains tools and evaluation artifacts for the manuscript "Model-driven Privacy".

Developers:
* Anonymous authors

## Structure

* `tools`:
  * `cs_generator` is our model-to-code generator targeting C# programming language.
  * `py_generator` is our model-to-code generator targeting Python programming language.
* `models`:
  * `ConfMS`: models of the conference management system application.
  * `Hipaa`: models of the health record manager application.
  * `MiniTwitPlus`: models of the social networking application.
* `artifacts`: Base
  * `minitwitplus` contains the baseline, unsecure implementation of Minitwit with simple function for generating and displaying advertisements on timeline.
  * `minitwitplus-manual` is `minitwitplus` with security and privacy enforcement, but manually implemented.
  * `hipaa-jacqueline` is the health record manager application taken from Jacqueline/Jeeves, Yang et. al., 2016

## Installation and Usage

### For C# generator:
```
cd cs_generator
cp models\<foldername> models\
cd scripts
.\run.sh <foldername>
```

### For Python generator:
```
cd py_generator
cp models\<foldername> models\
cd scripts
.\run.sh <foldername>
```

In both cases, the generated application located in the subdirectory `output` with the same name as <foldername>.
