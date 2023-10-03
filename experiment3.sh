#!/bin/bash

cd /app/case_studies/
python3 scripts.py 2
cd /app/
python3 experiment2.py

cd /app/case_studies/
python3 scripts.py 3
cd /app/
python3 experiment3.py