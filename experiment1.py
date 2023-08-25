import subprocess
from jinja2 import Environment, FileSystemLoader
import os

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
    languages = ["JSON"]

    folders = ["dm.json", "sm.json", "pm.json"]

    types = [
        "DM",
        "SM",
        "PM"
    ]

    for l in languages:
        for i,f in enumerate(folders):
            loc = get_loc_count(f"prototypes/cs_generator/models/{PROJECT_NAME}/{f}",l)
            loc_counts[f"{types[i]}{l}"] = loc
    return loc_counts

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

    with open('experiment1.tex', 'w') as tex_file:
        tex_file.write(rendered_tex)

    subprocess.run(['pdflatex', 'experiment1.tex'])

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
    
    
