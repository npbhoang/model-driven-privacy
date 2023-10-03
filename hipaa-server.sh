#!/bin/bash

cd /app/case_studies/baseline/hipaa
python2.7 manage.py makemigrations
python2.7 manage.py migrate
python2.7 manage.py runserver localhost:8000