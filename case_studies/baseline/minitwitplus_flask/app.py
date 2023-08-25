# Copyright (c) 2023 All Rights Reserved
# Generated code

from application import app
from flask import render_template, redirect, url_for, request
from flask_user import UserManager, user_registered, login_required, current_user
from dtm import db, User, RegUser, Visitor, DisplayPublicTimeline, GenerateRelevantMarketingEntities, DisplayRelevantPosts,  Role, Purpose, Consent, PersonalData, Message
from instrumentation import SecurityException, secure
from ptm import MiniTwitPlusPrivacyModel

import random

import os
import signal
import sys


PER_PAGE = 30

@user_registered.connect_via(app)
def after_user_registered_hook(sender, user, **extra):
    role = Role.query.filter_by(name=RegUser).one()
    user.role=role
    db.session.commit()

db.init_app(app)


with app.app_context():
    db.create_all()

    roles = Role.query.all()
    if len(roles) == 0:
        db.session.add(Role(name=RegUser))
        db.session.add(Role(name=Visitor))
        db.session.commit()

    purposes = Purpose.query.all()
    if len(purposes) == 0:
        db.session.add(Purpose(name=DisplayPublicTimeline))
        db.session.add(Purpose(name=GenerateRelevantMarketingEntities))
        db.session.add(Purpose(name=DisplayRelevantPosts))
        db.session.commit()
        p = Purpose.query.filter_by(name=DisplayPublicTimeline).first()
        db.session.commit()
        p = Purpose.query.filter_by(name=GenerateRelevantMarketingEntities).first()
        p.subpurposes.append(Purpose.query.filter_by(name=DisplayPublicTimeline).first())
        db.session.commit()
        p = Purpose.query.filter_by(name=DisplayRelevantPosts).first()
        p.subpurposes.append(Purpose.query.filter_by(name=DisplayPublicTimeline).first())
        db.session.commit()
        
    personaldata = PersonalData.query.all()
    if len(personaldata) == 0:
        db.session.add(PersonalData(name="User"))
        db.session.add(PersonalData(name="Follow"))
        db.session.commit()

    def P(ls):
        def lazy():
            return list(map(lambda x: Purpose.query.filter_by(name=x).first(),ls))
        return lazy

user_manager = UserManager(app, db,User)

# ENDPOINTS

@app.get('/policy')
@login_required
@secure(db,P([]))
def policy():
    consents = Consent.query.filter_by(user_id=current_user.id).all()
    model = MiniTwitPlusPrivacyModel.model
    newmodel = []
    for p,a,rs,_,d in model:
        purpose = Purpose.query.filter_by(name=p.name).first()
        for r in rs:
            data = PersonalData.query.filter_by(name=r["class"]).first()
            c = list(filter((lambda x: purpose in x.purposes and x.data == data),consents))
            if len(c) > 0:
                assert(len(c)==1)
                newmodel.append((p,a,r,d,c[0]))
            else:
                newmodel.append((p,a,r,d,None))

    return render_template('privacy.html', consents=consents, model=newmodel)
    
@app.get('/add_consent/<string:pd>/<string:p>')
@login_required
@secure(db,P([]))
def add_consent(pd,p):
    pd = PersonalData.query.filter_by(name=pd).first()
    p = Purpose.query.filter_by(name=p).first()
    c = Consent.query.filter_by(user_id=current_user.id,data=pd).first()
    if c is not None and p in c.purposes:
        return redirect(url_for('policy'))
    c = Consent(data=pd, user=current_user)
    c.purposes.append(p)
    db.session.add(c)
    db.session.commit()
    return redirect(url_for('policy'))

@app.get('/remove_consent/<int:id>')
@login_required
@secure(db,P([]))
def remove_consent(id):
    c = Consent.query.get(id)
    if c is not None:
        db.session.delete(c)
        db.session.commit()
    return redirect(url_for('policy'))

@app.route('/error')
def error():
    msg = "You are not allowed to access this page: Not a User"
    return render_template('error.html', message = msg)

@app.route('/')
@secure(db,P([]))
def main():
    return render_template("main.html",user=current_user,security_violation=True,msg="Implement the method stubs in app.py")

@app.route('/follow/<username>')
@login_required
@secure(db,P([]))
def follow(username):
    follows = User.query.filter_by(username=username).first()
    current_user.follows.append(follows)
    db.session.commit()
    return redirect(url_for('main'))

@app.route('/unfollow/<username>')
@login_required
@secure(db,P([]))
def unfollow(username):
    unfollows = User.query.filter_by(username=username).first()
    current_user.follows.remove(unfollows)
    db.session.commit()
    return redirect(url_for('main'))

@app.route('/public_timeline')
#@secure(db,P(['DisplayPublicTimeline']))
def public_timeline():
    if current_user.is_authenticated:
        # We retrieve followers of the current user for some later computation
        followers = current_user.follows
        messages = Message.query.order_by(Message.pub_date).limit(PER_PAGE).all()
        return render_template('timeline.html', messages=messages, ad=generate_ad(messages))
    else:
        messages = Message.query.order_by(Message.pub_date).limit(PER_PAGE).all()
        return render_template('timeline.html', messages=messages, ad=[])

@app.route('/user_timeline/<username>')
@login_required
@secure(db,P([]))
def user_timeline(username):
    profile_user = User.query.filter_by(username=username).first()
    is_current = (current_user.username==username)
    followed = False
    if not is_current:
        followed = current_user in profile_user.followers
    messages = Message.query.all()
    user_messages = []
    for m in messages:
        if profile_user in m.author:
            user_messages.append(m)
    return render_template('timeline.html', messages=user_messages,
                           followed=followed,profile_user=profile_user,
                           is_current=is_current, ad=[])

#@secure(db,P([]))
def generate_ad(messages):
    """Generates personalized advertisement based on the user browsing."""
    all_message_texts = "".join([message.text for message in messages])
    # We retrieve gender and age of the user for some computations
    gender = current_user.gender
    age = current_user.age
    if "editor" in all_message_texts:
        return {"title": "Emacs",
                "text":  "... is the best text editor",
                "link": "https://emacs.org"}
    elif "OS" in all_message_texts:
        return {"title": "Linux",
                "text": "... has the best kernel",
                "link": "https://linux.org"}
    else:
        return {"title": "Lausanne",
                "text": "... has the best conferences",
                "link": "https://lausanne.ch"}

@app.route('/add_message', methods=['POST'])
@login_required
@secure(db,P([]))
def add_message():
    """Registers a new message for the user."""
    if request.form['text']:
        message = Message(text=request.form['text'], pub_date=random.randint(1,100))
        message.author.append(current_user)
        db.session.add(message)
        db.session.commit()
    return redirect(url_for('user_timeline', username=current_user.username))


@app.route('/shutdown', methods=['GET'])
def shutdown():
    print("Shutting down the server gracefully...")
    os.kill(os.getpid(), signal.SIGINT)
    return "Server shutting down..."