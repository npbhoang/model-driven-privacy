#!/bin/bash

cd /app/prototypes/cs_generator/scripts/
./run.sh ConfMS
cd /app/prototypes/py_generator/scripts/
./run.sh ConfMS
cd /app/
python3 experiment1.py
