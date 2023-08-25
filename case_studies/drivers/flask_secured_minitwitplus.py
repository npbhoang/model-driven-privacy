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

import os


class Scenario:

    register_url = "http://localhost:5000/user/register"
    login_url = "http://localhost:5000/user/sign-in"
    timeline_url = "http://localhost:5000/public_timeline"
    add_message_url = "http://localhost:5000/add_message"
    follow_url = "http://localhost:5000/follow/{username}"

    def __init__(self, sc, app_cmd, database, base_size):
        self.sc = sc
        self.app_cmd = app_cmd
        self.database = database
        self.base_size = base_size

    def generate_random_message(self):
        #author = random.choice(users)[0]
        text = lorem.paragraph()
        date = int(round(datetime.now().timestamp()))
        return f'("{text}", "{date}")'
        
    def initialize(self, config):
        """Function to be executed before running the measurements"""
        self.u, self.n = config
        pref = f'flask_minitwitplus.initialize (sc={self.sc}, u={self.u}, n={self.n})'

        with Task(pref, 'Initializing database', cplx=True) as task:
            with Subtask('Opening database', task):
                db = sqlite3.connect(self.database)
                cur = db.cursor()
                users = cur.execute("SELECT id FROM user").fetchall()
                messages = cur.execute("SELECT id FROM message").fetchall()

            if len(users) > self.u:
                with Subtask(f'Deleting {len(users)-self.u} users', task):
                    cur.execute(f"DELETE FROM user ORDER BY id DESC LIMIT {len(users)-self.u}")
                    users = cur.execute("SELECT id FROM user").fetchall()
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
                    users = cur.execute("SELECT id FROM user").fetchall()
                    assert(len(users) == self.u)

            if len(messages) > self.n:
                with Subtask(f'Deleting {len(messages)-self.n} messages', task):
                    cur.execute(f"DELETE FROM message ORDER BY message_id DESC LIMIT {len(messages)-self.n}")
                    cur.execute(f"DELETE FROM authorship ORDER BY message_id DESC LIMIT {len(messages)-self.n}")
                    messages = cur.execute("SELECT id FROM message").fetchall()
                    authorships = cur.execute("SELECT user_id FROM authorship").fetchall()
                    assert(len(messages) == self.n)
                    assert(len(authorships) == self.n)
                    
            elif len(messages) < self.n:
                with Subtask(f'Adding {self.n-len(messages)} messages', task):
                    for i in range(len(messages), self.n):
                        data = cur.execute(f"INSERT INTO message (text, pub_date) VALUES {self.generate_random_message()} returning id")
                        id = data.fetchone()[0]
                        cur.execute(f"INSERT INTO authorship (user_id, message_id) VALUES ({random.choice(users)[0]}, {id})")
                    messages = cur.execute("SELECT id FROM message").fetchall()
                    authorships = cur.execute("SELECT user_id FROM authorship").fetchall()
                    assert(len(messages) == self.n)
                    assert(len(authorships) == self.n)
            
            with Subtask('Committing and closing database', task):
                cur.close()
                db.commit()
                db.close()

        with Task(pref, 'Starting Minitwit Flask application'):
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
        if self.sc == 'add_message':
            with Task('flask_minitwitplus.run', 'Deleting last message'):
                db = sqlite3.connect(self.database)
                cur = db.cursor()
                cur.execute(f"DELETE FROM message ORDER BY message_id DESC LIMIT 1")
                cur.close()
                db.commit()
                db.close()

    def run(self):
        """Function performing the measurement"""
        if self.sc == 'timeline':
            with Task('flask_minitwitplus.run', 'Measurement for scenario "Timeline"'):
                r = self.session.get(self.timeline_url)
                #with open('timeline_response.html', 'w') as f:
                #    f.write(r.text) 
                assert(r.ok)
                t = r.elapsed.total_seconds()
            return {'sc': self.sc, 'u': self.u, 'n': self.n, 't': t}

    def finalize(self):
        """Function to be executed after performing the measurements"""
        with Task('flask_minitwitplus.finalize', 'Killing Minitwit Flask application'):
            self.proc.kill()

class Application:
    
    app_cmd  = ["python3", "baseline/minitwitplus_flask/app.py"]
    database = "baseline/minitwitplus_flask/instance/app.db"

    def start(self):
        """Function to be executed before running any scenarios"""
        with Task('flask_minitwitplus.start', 'Starting evaluation') as task:
            
            with Subtask('Opening database', task):
                
                db = sqlite3.connect(self.database)
                cur = db.cursor()
                
            with Subtask('Cleaning database', task):
                cur.execute(f"DELETE FROM user WHERE 1=1")
                cur.execute(f"DELETE FROM message WHERE 1=1")
                cur.execute(f"DELETE FROM authorship WHERE 1=1")
                cur.execute(f"DELETE FROM follow WHERE 1=1")

            #cur.execute('VACUUM')
            self.base_size = os.stat(self.database).st_size
                
            with Subtask('Committing and closing database', task):
                cur.close()
                db.commit()
                db.close()

    def stop(self):
        """Function to be executed after running all scenarios"""
        with Task('flask_minitwitplus.stop', 'Stopping evaluation'):
            pass

    def scenarios(self):
        """Return the list of available scenarios"""
        with Task('flask_minitwitplus.scenarios', 'Computing scenarios'):
            scenarios = [
                         #Scenario('add_message', self.app_cmd, self.database),
                         Scenario('timeline', self.app_cmd, self.database, self.base_size)
                         ]
        return scenarios

    def configurations(self):
        """Return the list of available parameter configurations"""
        with Task('flask_minitwitplus.configurations', 'Computing configurations'):
            # u: number of users
            N_u = 4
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
