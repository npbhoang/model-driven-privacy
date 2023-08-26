#!/bin/bash

cd prototypes/cs_generator/scripts/
./run.sh ConfMS
cd prototypes/py_generator/scripts/
./run.sh ConfMS
cd /app/
python3 experiment1.py

cd case_studies/
python3 scripts.py 2
cd /app/
python3 experiment2.py

cd case_studies/
python3 scripts.py 3
cd /app/
python3 experiment3.py