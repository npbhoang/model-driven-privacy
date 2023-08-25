from subprocess import Popen, PIPE, STDOUT
from datetime import datetime
from time import sleep
import random
import sqlite3
import requests

from werkzeug.security import generate_password_hash
from lorem_text import lorem

from bs4 import BeautifulSoup
from tools import Task, Subtask


class Scenario:

    register_url = "http://localhost:5000/user/register"
    login_url = "http://localhost:5000/user/sign-in"
    index_url = "http://localhost:5000/index"
    add_consent = "http://localhost:5000/add_consent/{personaldata}/{purpose}"

    def __init__(self, sc, app_cmd, database):
        self.sc = sc
        self.app_cmd = app_cmd
        self.database = database
        
    def initialize(self, config):
        """Function to be executed before running the measurements"""
        self.u, self.n = config
        pref = f'flask_hipaa.initialize (sc={self.sc}, u={self.u}, n={self.n})'

        with Task(pref, 'Initializing database', cplx=True) as task:
            with Subtask('Opening database', task):
                print(self.database)
                db = sqlite3.connect(self.database)
                cur = db.cursor()
                users = cur.execute("SELECT id FROM userprofile").fetchall()
                individuals = cur.execute("SELECT id FROM individual").fetchall()

            if len(users) > self.u:
                with Subtask(f'Deleting {len(users)-self.u} users', task):
                    cur.execute(f"DELETE FROM userprofile ORDER BY id DESC LIMIT {len(users)-self.u}")
                    users = cur.execute("SELECT id FROM userprofile").fetchall()
                    assert(len(users) == self.u)

            elif len(users) < self.u:
                with Subtask(f'Adding {self.u-len(users)} users', task):
                    for i in range(len(users), self.u):
                        self.session = requests.Session()
                        soup = BeautifulSoup(self.session.get(self.login_url).content, features='html.parser')
                        csrftoken = soup.find('input', {"name": 'csrf_token'})['value']
                        r = self.session.post(self.register_url, data={"username": f"user{i}", "password": "Abc@12345", "csrf_token": csrftoken})
                        #to_insert = f'("user{i}", "user{i}@mail.com", "' + f'password{i}' + '")'
                        #data = cur.execute(f"INSERT INTO user (username, email, password) VALUES {to_insert}")
                        #with open('register_response.html', 'w') as f:
                        #    f.write(r.text) 
                        assert(r.ok)
                        r = self.session.get(self.add_consent.format(personaldata="userprofile",purpose="Indexing"))
                        #with open('consent_response.html', 'w') as f:
                        #    f.write(r.text) 
                        assert(r.ok)
                    users = cur.execute("SELECT id FROM userprofile").fetchall()
                    assert(len(users) == self.u)

            if len(individuals) > self.n:
                with Subtask(f'Deleting {len(individuals)-self.n} messages', task):
                    cur.execute(f'DELETE FROM individual ORDER BY id DESC LIMiT {len(individuals)-self.n}')
                    individuals = cur.execute("SELECT id FROM individual").fetchall()
                    assert(len(individuals) == self.n)

            elif len(individuals) < self.n:
                with Subtask(f'Adding {self.n-len(individuals)} messages', task):
                    to_insert2 = [f'("firstname{i}", 1)'
                                  for i in range(len(individuals), self.n)]
                    cur.execute(f"INSERT INTO individual (firstname, owner_id) VALUES {','.join(to_insert2)}")
                    individuals = cur.execute("SELECT id FROM individual").fetchall()
                    assert(len(individuals) == self.n)
            
            with Subtask('Committing and closing database', task):
                cur.close()
                db.commit()
                db.close()

        with Task(pref, 'Starting Hipaa Flask application'):
            self.proc = Popen(self.app_cmd, stdin=PIPE, stdout=PIPE, stderr=STDOUT, text=True)
            sleep(1)

        with Task(pref, 'Logging in with user 1') as task:
            self.session = requests.Session()
            soup = BeautifulSoup(self.session.get(self.login_url).content, features='html.parser')
            csrftoken = soup.find('input', {"name": 'csrf_token'})['value']
            r = self.session.post(self.login_url, data={"username": "user0", "password": "Abc@12345", \
                                                        "csrf_token": csrftoken})
            #with open('login_response.html', 'w') as f:
            #    f.write(r.text) 
            assert(r.ok)
            # Adding followings
            for i in range(1,len(users)):
                r = self.session.get(self.follow_url.format(username=f"user{i}"))
                #with open('follow_response.html', 'w') as f:
                #    f.write(r.text)
                assert(r.ok)

    def continue_(self):
        """Function to be executed between two instances of the same measurement"""
        pass

    def run(self):
        """Function performing the measurement"""
        if self.sc == 'indexing':
            with Task('flask_hipaa.run', 'Measurement for scenario "Indexing"'):
                r = self.session.get(self.index_url)
                #with open('index_response.html', 'w') as f:
                #    f.write(r.text) 
                assert(r.ok)
                t = r.elapsed.total_seconds()
            return {'sc': self.sc, 'u': self.u, 'n': self.n, 't': t}

    def finalize(self):
        """Function to be executed after performing the measurements"""
        with Task('flask_hipaa.finalize', 'Killing Minitwit Flask application'):
            self.proc.kill()

class Application:
    
    app_cmd  = ["python3", "baseline/hipaa_flask/app.py"]
    database = "baseline/hipaa_flask/instance/app.db"

    def start(self):
        """Function to be executed before running any scenarios"""
        with Task('flask_hipaa.start', 'Starting evaluation') as task:
            
            with Subtask('Opening database', task):
                
                db = sqlite3.connect(self.database)
                cur = db.cursor()
                
            with Subtask('Cleaning database', task):
                cur.execute(f"DELETE FROM userprofile WHERE 1=1")
                cur.execute(f"DELETE FROM consent WHERE 1=1")
                cur.execute(f"DELETE FROM individual WHERE 1=1")
                cur.execute(f"DELETE FROM consentedpurposes WHERE 1=1")
                
            with Subtask('Committing and closing database', task):
                cur.close()
                db.commit()
                db.close()

    def stop(self):
        """Function to be executed after running all scenarios"""
        with Task('flask_hipaa.stop', 'Stopping evaluation'):
            pass

    def scenarios(self):
        """Return the list of available scenarios"""
        with Task('flask_hipaa.scenarios', 'Computing scenarios'):
            scenarios = [
                         #Scenario('add_message', self.app_cmd, self.database),
                         Scenario('indexing', self.app_cmd, self.database),
                         ]
        return scenarios

    def configurations(self):
        """Return the list of available parameter configurations"""
        with Task('flask_hipaa.configurations', 'Computing configurations'):
            # u: number of users
            N_u = 1
            #us = [2**i for i in range(0, N_u+1)]
            # n: number of messages
            N_n = 10
            ns = [2**i for i in range(0, N_n+1)]
            # configs = us x ns
            configs = [(N_u, n) for n in ns]
        return configs
    
    def dep_vars(self):
        """Return the list of the dependent vars in the results"""
        return ["t"]

    def indep_vars(self):
        """Return the list of the independent vars in the results"""
        return ["sc", "u", "n"]
