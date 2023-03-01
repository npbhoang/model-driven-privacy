#!/usr/bin/env python3
"""
@author: Hoang Nguyen
"""

import os
import shutil
import json
from jinja2 import Environment, FileSystemLoader, select_autoescape

"""
Simple C# generator for privacy enhanced web applications
"""
BASE_DIRECTORY = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

"""
JSON parser
"""
class JSONObject(object):
    def __init__(self, d):
        self.__dict__ = d

"""
Directory navigation
"""
def clean_dir(*path):
    dir = os.path.join(BASE_DIRECTORY, *path)
    if os.path.exists(dir):
        shutil.rmtree(dir)
    os.mkdir(dir)

def set_working_directory(*path):
    dir = os.path.join(BASE_DIRECTORY, *path)
    os.chdir(dir)

"""
Auxiliary functions
"""

types = {"String":'string',
         "Boolean":'bool',
         "Integer":'long',
         "None": "void"}

def type(t):
    """
    Get .NET corresponding types
    """
    if t in types:
        return types[t]
    return t

def isPersonalData(c, pm):
    """
    return True if c is a personalData w.r.t. model pm
    """
    for p in pm['personalData']:
        if p == c['class']:
            return True
    return False

def label(c,met,pm):
    """
    label actual purposes to method met of class c w.r.t. model pm
    """
    # TODO: Extend with the multiple purposes
    for p in pm['purposes']:
        for end in p['endpoints']:
            if end['class'] == c['class'] and end['met'] == met:
                return f"(purpose=\"p['name']\")"
    return ""

### Main generator

def generate_class(projectname,c,sm,pm):
    """
    Generate class
    """
    class_file = os.path.join(BASE_DIRECTORY, "output", projectname, "Models", f"{c['class']}.cs")
    set_working_directory("resources", "templates", "dm")
    env = Environment(
        loader=FileSystemLoader("."),
        autoescape=select_autoescape()
    )

    t = env.get_template("template.cs")
    t.globals['type'] = type
    t.globals['label'] = label
    t.globals['isPersonalData'] = isPersonalData

    render = t.render(projectname=projectname,c=c,sm=sm,pm=pm)

    with open(class_file,"w+",encoding="utf-8") as f:
        f.write(render)

def set_up_security(projectname):
    filenames = ['AssociationClassAttribute', 'ClassAttribute', 'SecuredMethod', 'SecuredDataAttribute', 'SecurityEnforcer', 'UnauthorizedActionException']

    set_working_directory("resources", "templates", "sm")
    env = Environment(
            loader=FileSystemLoader("."),
            autoescape=select_autoescape()
        )

    clean_dir("output", projectname, "Security")
    for filename in filenames:
        target = os.path.join(BASE_DIRECTORY, "output", projectname, "Security", f"{filename}.cs")
        
        t = env.get_template(f"{filename}.cs")
        render = t.render(projectname=projectname,dm=dm,pm=pm,sm=sm)
        with open(target,"w+",encoding="utf-8") as f:
            f.write(render)

    set_working_directory("resources", "templates", "sm")
    application_user_target = os.path.join(BASE_DIRECTORY, "output", projectname, "Models", "ApplicationUser.cs")
    env = Environment(
        loader=FileSystemLoader("."),
        autoescape=select_autoescape()
    )
    t = env.get_template("ApplicationUser.cs")
    render = t.render(projectname=projectname)
    with open(application_user_target,"w+",encoding="utf-8") as f:
        f.write(render)

def set_up_db_context(projectname,dm):
    filenames = ['ApplicationDbContext', 'PurposeConfiguration', 'Context']

    set_working_directory("resources", "templates", "auxiliary")
    env = Environment(
            loader=FileSystemLoader("."),
            autoescape=select_autoescape()
        )

    clean_dir("output", projectname, "Data")
    for filename in filenames:
        application_user_target = os.path.join(BASE_DIRECTORY, "output", projectname, "Data", f"{filename}.cs")
        
        t = env.get_template(f"{filename}.cs")
        render = t.render(projectname=projectname,dm=dm,pm=pm,sm=sm)
        with open(application_user_target,"w+",encoding="utf-8") as f:
            f.write(render)

    application_user_target = os.path.join(BASE_DIRECTORY, "output", projectname, "Program.cs")
    env = Environment(
        loader=FileSystemLoader("."),
        autoescape=select_autoescape()
    )
    t = env.get_template("Program.cs")
    render = t.render(projectname=projectname)
    with open(application_user_target,"w+",encoding="utf-8") as f:
        f.write(render)

    application_user_target = os.path.join(BASE_DIRECTORY, "output", projectname, "appsettings.json")
    env = Environment(
        loader=FileSystemLoader("."),
        autoescape=select_autoescape()
    )
    t = env.get_template("appsettings.json")
    render = t.render(projectname=projectname)
    with open(application_user_target,"w+",encoding="utf-8") as f:
        f.write(render)

def set_up_consent(projectname):
    filenames = ['Consent', 'Purpose', 'PersonalData', 'Ownership']

    set_working_directory("resources", "templates", "pm")
    env = Environment(
        loader=FileSystemLoader("."),
        autoescape=select_autoescape()
    )

    for filename in filenames:
        target = os.path.join(BASE_DIRECTORY, "output", projectname, "Models", f"{filename}.cs")
        t = env.get_template(f"{filename}.cs")
        render = t.render(projectname=projectname,
                          sm=sm, 
                          pm=pm,
                          dm=dm)
        with open(target,"w+",encoding="utf-8") as f:
            f.write(render)

def set_up_aspect(projectname, sm, pm):
    set_working_directory("resources", "templates", "pm")

    filenames = ['PersonalDataAttribute', 'PrivacyException', 'PrivacyEnforcer']
    
    env = Environment(
        loader=FileSystemLoader("."),
        autoescape=select_autoescape()
    )

    clean_dir("output", projectname, "Privacy")
    for filename in filenames:
        target = os.path.join(BASE_DIRECTORY, "output", projectname, "Privacy", f"{filename}.cs")
        t = env.get_template(f"{filename}.cs")
        render = t.render(projectname=projectname,
                          sm=sm, 
                          pm=pm,
                          dm=dm)
        with open(target,"w+",encoding="utf-8") as f:
            f.write(render)

def set_up_consent_collect_page(projectname,sm,pm):

    set_working_directory("resources", "templates", "pm")

    clean_dir("output", projectname, "Views", "CollectConsent")
    view_target = os.path.join(BASE_DIRECTORY, "output", projectname, "Views", "CollectConsent", "Index.cshtml")
    env = Environment(
        loader=FileSystemLoader("."),
        autoescape=select_autoescape()
    )
    t = env.get_template("Index.cshtml")
    render = t.render(projectname=projectname)
    with open(view_target,"w+",encoding="utf-8") as f:
        f.write(render)

    controller_target = os.path.join(BASE_DIRECTORY, "output", projectname, "Controllers", "CollectConsentController.cs")
    env = Environment(
        loader=FileSystemLoader("."),
        autoescape=select_autoescape()
    )
    t = env.get_template("CollectConsentController.cs")
    render = t.render(projectname=projectname,sm=sm)
    with open(controller_target,"w+",encoding="utf-8") as f:
        f.write(render)

    model_target = os.path.join(BASE_DIRECTORY, "output", projectname, "Models", "Policy.cs")
    env = Environment(
        loader=FileSystemLoader("."),
        autoescape=select_autoescape()
    )
    t = env.get_template("Policy.cs")
    render = t.render(projectname=projectname,pm=pm)
    with open(model_target,"w+",encoding="utf-8") as f:
        f.write(render)
   
def generate_project(projectname,dm,sm,pm):
    """
    Code generation from models
    """
    set_up_security(projectname)
    set_up_consent(projectname)
    set_up_db_context(projectname,dm)
    set_up_aspect(projectname,sm,pm)
    for c in dm:
        generate_class(projectname,c,sm,pm)
    set_up_consent_collect_page(projectname,sm,pm)

if __name__ == "__main__":
    
    print("Running parser with root directory " + BASE_DIRECTORY)

    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('-p','--projectname', help='project name', required=True)              
    args = parser.parse_args()

    set_working_directory("models", args.projectname)
    with open("dm.json", "r") as f:
        dm = json.load(f)
    with open("sm.json", "r") as f:
        sm = json.load(f)
    with open("pm.json", "r") as f:
        pm = json.load(f)

    generate_project(args.projectname,dm,sm,pm)
