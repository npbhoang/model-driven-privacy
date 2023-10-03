import subprocess
import concurrent.futures
import requests
import time
import signal
import argparse

COMMANDS = [
    {
        "flag": "flask", 
        "servercmd": [
            ["python3", "minitwit.py"]
        ],
        "serverdir": "baseline/minitwitplus",
        "testcmd": ["python3", "privacy_test.py", "baseline_minitwitplus", "-f", "output"],
        "testdir": "."
    },
    {
        "flag": "flask", 
        "servercmd": [
            ["python3", "minitwit.py"]
        ],
        "serverdir": "baseline/minitwitplus_secured",
        "testcmd": ["python3", "privacy_test.py", "secured_minitwitplus", "-f", "output"],
        "testdir": "."
    },
    {
        "flag": "flask", 
        "servercmd": [
            ["flask", "--app", "app.py", "run", "--host=0.0.0.0"]
        ],
        "serverdir": "baseline/minitwitplus_flask",
        "testcmd": ["python3", "privacy_test.py", "flask_secured_minitwitplus", "-f", "output"],
        "testdir": "."
    },
    # {
    #     "flag": "django", 
    #     "servercmd": [
    #         ["python2.7", "manage.py", "makemigrations"],
    #         ["python2.7", "manage.py", "migrate"],
    #         ["python2.7", "manage.py", "runserver", "0.0.0.0:5000"]
    #     ],
    #     "serverdir": "baseline/hipaa",
    #     "testcmd": ["python3", "privacy_test.py", "jacqueline_hipaa", "-f", "output"],
    #     "testdir": "."
    # },
    {
        "flag": "flask", 
        "servercmd": [
            ["flask", "--app", "app.py", "run", "--host=0.0.0.0"]
        ],
        "serverdir": "baseline/hipaa_flask",
        "testcmd": ["python3", "privacy_test.py", "flask_hipaa", "-f", "output"],
        "testdir": "."
    }
]

def stop_flask_server():
    print("Stopping flask server...")
    requests.get("http://127.0.0.1:5000/shutdown")  

# def stop_django_server():
#     print("Stopping django server...")
#     requests.get("http://127.0.0.1:8000/shutdown/")  

def run_command(command, directory):
    process = subprocess.Popen(command, cwd=directory, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return process

def display_output(process):
    while True:
        output = process.stdout.readline().decode('utf-8')
        if not output:
            break
        print(output, end='')

def main(experiment):

    if experiment == 2:
        iterations = COMMANDS[:3]  
    elif experiment == 3:
        iterations = COMMANDS[3:]  
    else:
        print("Invalid experiment number")
        return

    for iteration in iterations:
        for command in iteration["servercmd"][:-1]:
            with concurrent.futures.ThreadPoolExecutor() as executor:
                future = executor.submit(run_command, command, iteration["serverdir"])
                print("Running command:", " ".join(command))
                process = future.result()

        final_command = iteration["servercmd"][-1]
        with concurrent.futures.ThreadPoolExecutor() as executor:
            future_servercmd = executor.submit(run_command, final_command, iteration["serverdir"])
            print("Running final command:", " ".join(final_command))

        import time
        time.sleep(10)

        with concurrent.futures.ThreadPoolExecutor() as executor:
            future_testcmd = executor.submit(run_command, iteration["testcmd"], iteration["testdir"])
            print("Running command:", iteration["testcmd"])
            display_output(future_testcmd.result())
            print("\n")

        if iteration["flag"] == "flask":
            stop_flask_server()
        elif iteration["flag"] == "django":
            stop_django_server()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run experiment 2 and 3")
    parser.add_argument("experiment", type=int, choices=[2, 3], help="Specify the experiment to run (2 or 3)")
    args = parser.parse_args()

    main(args.experiment)
