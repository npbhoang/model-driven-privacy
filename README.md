# Model-driven Privacy

This repository contains tools and evaluation artifacts for the manuscript "Model-driven Privacy".

Developers:
* Anonymous authors

## Structure

* `tools`: prototypes of our model-driven approach.
  * `cs_generator` is our model-to-code generator targeting C# programming language.
  * `py_generator` is our model-to-code generator targeting Python programming language.
* `models`: consists of models (data models, security models, privacy models) for different applications.
  * `ConfMS`: models of the conference management system application.
  * `Hipaa`: models of the health record manager application.
  * `MiniTwitPlus`: models of the social networking application.
* `artifacts`: consists of baseline artifacts
  * `minitwitplus` contains the baseline, unsecure implementation of [Minitwit](https://github.com/Viasat/minitwit) with simple function for generating and displaying advertisements on timeline.
  * `minitwitplus-manual` is `minitwitplus` with security and privacy enforcement, but manually implemented.
  * `hipaa-jacqueline` is the health record manager application taken from [Jacqueline/Jeeves](https://github.com/jeanqasaur/jeeves), (from Yang et. al., 2016).

## Installation and Usage

### Requirements
* C#: dotnet v.7.0.x.
* Python: python v.3.10.x.

### For C# generator:
```
cd tools/cs_generator/
cp -r ../../models/<modelname>/ models/
cd scripts
./run.sh <modelname>
```

### For Python generator:
```
cd tools/py_generator/
cp -r ../../models/<modelname>/ models/
cd scripts
./run.sh <modelname>
```

In both cases, the generated application located in the subdirectory `output` with the same name as `<modelname>`.
