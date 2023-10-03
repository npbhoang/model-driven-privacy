import subprocess
from jinja2 import Environment, FileSystemLoader
import os
import json

def get_loc_count(folder_path, language):
    command = f'cloc --quiet --sum-one --include-lang={language} {folder_path}'
    result = subprocess.run(command, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)

    if result.returncode == 0:
        try:
            loc_output = result.stdout.strip()
            loc_lines = loc_output.split('\n')
            
            for line in loc_lines:
                if language in line:
                    loc_count = int(line.split()[4])
                    return loc_count
            
            return 0

        except IndexError:
            print("Error parsing cloc output.")
    else:
        print("Error running cloc command:", result.stderr)
    
    return None

def evaluate_cs_implemented(log_counts):
    languages = ["C#", "Razor"]

    folders = [
        "Controllers",
        "Data",
        "Error",
        "Models",
        "Privacy",
        "Security",
        "Views"
    ]

    for l in languages:
        total_loc = sum([get_loc_count(f"case_studies/baseline/{PROJECT_NAME}-asp/{path}",l) for path in folders])
        loc_counts[f"TotalImplemented{l.replace('#','S')}"] = total_loc
    return loc_counts

def evaluate_cs(log_counts):
    languages = ["C#", "Razor"]

    folders = [
        "Controllers",
        "Data",
        "Error",
        "Models",
        "Privacy",
        "Security",
        "Views"
    ]

    classes_y_methodstubs = ["Models"]  
    securityEM = ["Security"]
    privacyEM = ["Privacy/PersonalDataAttribute.cs"]
    consent_collection = ["Controllers/PrivacyController.cs","Views/Privacy"]
    purpose_tracking = ["Privacy/PurposeTracking.cs"]

    considerations = [
        classes_y_methodstubs,
        securityEM,
        privacyEM,
        consent_collection,
        purpose_tracking
    ]

    types = [
        "Classes",
        "SecurityEM",
        "PrivacyEM",
        "ConsentCollection",
        "PurposeTracking"
    ]

    for l in languages:
        total_loc = sum([get_loc_count(f"prototypes/cs_generator/output/{PROJECT_NAME}/{path}",l) for path in folders])
        loc_counts[f"Total{l.replace('#','S')}"] = total_loc
        for i,c in enumerate(considerations):
            loc = sum([get_loc_count(f"prototypes/cs_generator/output/{PROJECT_NAME}/{path}",l) for path in c])
            total_loc = total_loc - loc
            loc_counts[f"{types[i]}{l.replace('#','S')}"] = loc
        loc_counts[f"Others{l.replace('#','S')}"] = total_loc
    return loc_counts

def evaluate_py(log_counts):
    languages = ["Python", "HTML"]

    classes_y_methodstubs = ["dtm.py", "app.py"]  
    securityEM = ["stm.py", "security_model.py"]
    privacyEM = ["ptm.py", "privacy_model.py"]
    consent_collection = ["templates/privacy.html"]

    considerations = [
        classes_y_methodstubs,
        securityEM,
        privacyEM,
        consent_collection
    ]

    types = [
        "Classes",
        "SecurityEM",
        "PrivacyEM",
        "ConsentCollection"
    ]

    for l in languages:
        total_loc = get_loc_count(f"prototypes/py_generator/output/{PROJECT_NAME}/",l)
        loc_counts[f"Total{l}"] = total_loc
        for i,c in enumerate(considerations):
            loc = sum([get_loc_count(f"prototypes/py_generator/output/{PROJECT_NAME}/{path}",l) for path in c])
            loc_counts[f"{types[i]}{l}"] = loc
            total_loc = total_loc - loc
        loc_counts[f"Others{l}"] = total_loc
    return loc_counts

def evaluate_models(loc_counts):
    
    # the size of data model
    # by summing the number of defined sorts, attributes, methods, and associations
    try: 
        with open(f'prototypes/cs_generator/models/{PROJECT_NAME}/dm.json', 'r') as file: 
            data = json.load(file) 
            loc_counts["DMJSON"] = calculate_dm_sum(data) 
    except FileNotFoundError: 
        loc_counts["DMJSON"] = 0
    # a security models size is the size of its permission assignment relation
    try: 
        with open(f'prototypes/cs_generator/models/{PROJECT_NAME}/sm.json', 'r') as file: 
            data = json.load(file) 
            loc_counts["SMJSON"] = calculate_sm_sum(data) 
    except FileNotFoundError: 
        loc_counts["SMJSON"] = 0
    # a privacy models size is the sum of the number of declared and actual purposes  
    try: 
        with open(f'prototypes/cs_generator/models/{PROJECT_NAME}/pm.json', 'r') as file: 
            data = json.load(file) 
            loc_counts["PMJSON"] = calculate_pm_sum(data) 
    except FileNotFoundError: 
        loc_counts["PMJSON"] = 0

    return loc_counts

def calculate_dm_sum(json_data): 
    num_classes = len(json_data) 
    num_attributes = sum(len(cls.get("attributes", [])) for cls in json_data) 
    num_methods = sum(len(cls.get("methods", [])) for cls in json_data) 
    return num_classes + num_attributes + num_methods 

def calculate_sm_sum(json_data): 
    if "policy" in json_data:
        return len(json_data["policy"])
    else:
        return 0    
    
def calculate_pm_sum(json_data): 
    declared_purposes = 0
    actual_purposes = 0
    if "purposes" in json_data:
        declared_purposes = len(json_data["purposes"])
    if "policy" in json_data:
        actual_purposes = len(json_data["policy"])
    return declared_purposes + actual_purposes

def evaluate_py_implemented(log_counts):
    languages = ["Python", "HTML"]
    for l in languages:
        total_loc = get_loc_count(f"case_studies/baseline/{PROJECT_NAME}-flask/",l)
        loc_counts[f"TotalImplemented{l.replace('#','S')}"] = total_loc
    return loc_counts

def render_and_compile(loc_counts):
    env = Environment(loader=FileSystemLoader('.'),
                      block_start_string='[%', block_end_string='%]',
                      variable_start_string='[!', variable_end_string='!]',
                      comment_start_string='[#', comment_end_string='#]')
    template = env.get_template('template.tex')
    rendered_tex = template.render(loc=loc_counts)

    with open('experiment2.tex', 'w') as tex_file:
        tex_file.write(rendered_tex)

    subprocess.run(['pdflatex', 'experiment2.tex'])

if __name__ == "__main__":

    # Experiment 1 focuses on ConfMS application
    PROJECT_NAME = "ConfMS"

    loc_counts = {}

    # Count the number of lines of code in data, security, and privacy models.
    loc_counts = evaluate_models(loc_counts)

    # Count the number of lines of code of different categories.
    loc_counts = evaluate_cs(loc_counts)

    # Count the number of lines of code of the implemented C# version.
    loc_counts = evaluate_cs_implemented(loc_counts)

    # Count the number of lines of code of different categories.
    loc_counts = evaluate_py(loc_counts)

    # Count the number of lines of code of the implemented Python version.
    loc_counts = evaluate_py_implemented(loc_counts)

    # Render and compile LaTex file
    render_and_compile(loc_counts)
    
    
