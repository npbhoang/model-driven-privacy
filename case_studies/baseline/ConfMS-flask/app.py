# Copyright (c) 2023 All Rights Reserved
# Generated code

from application import app
from flask import render_template, redirect, url_for, request
from flask_user import UserManager, user_registered, login_required, current_user
from dtm import db, Researcher, Chair, PC, Normal, Visitor, PublishPaper, AssignReviewer, RecommendPapers,  Role, Purpose, Consent, PersonalData, Paper, authorship, reviewship
from instrumentation import SecurityException, secure
from ptm import ConfMSPrivacyModel

import logging

@user_registered.connect_via(app)
def after_user_registered_hook(sender, user, **extra):
    role = Role.query.filter_by(name=Normal).one()
    user.role=role
    db.session.commit()

db.init_app(app)

logging.basicConfig(level=logging.DEBUG)


with app.app_context():
    db.create_all()

    roles = Role.query.all()
    if len(roles) == 0:
        db.session.add(Role(name=Chair))
        db.session.add(Role(name=PC))
        db.session.add(Role(name=Normal))
        db.session.add(Role(name=Visitor))
        db.session.commit()

    purposes = Purpose.query.all()
    if len(purposes) == 0:
        db.session.add(Purpose(name=PublishPaper))
        db.session.add(Purpose(name=AssignReviewer))
        db.session.add(Purpose(name=RecommendPapers))
        db.session.commit()
        p = Purpose.query.filter_by(name=PublishPaper).first()
        db.session.commit()
        p = Purpose.query.filter_by(name=AssignReviewer).first()
        db.session.commit()
        p = Purpose.query.filter_by(name=RecommendPapers).first()
        db.session.commit()
        
    personaldata = PersonalData.query.all()
    if len(personaldata) == 0:
        db.session.add(PersonalData(name="Researcher"))
        db.session.commit()

    def P(ls):
        def lazy():
            return list(map(lambda x: Purpose.query.filter_by(name=x).first(),ls))
        return lazy

user_manager = UserManager(app, db,Researcher)

# ENDPOINTS

@app.get('/policy')
@login_required
@secure(db,P([]))
def policy():
    consents = Consent.query.filter_by(user_id=current_user.id).all()
    model = ConfMSPrivacyModel.model
    newmodel = []
    tmpmodel = {}
    for p,a,rs,_,d in model:
        purpose = Purpose.query.filter_by(name=p.name).first()
        for r in rs:
            data = PersonalData.query.filter_by(name=r["class"]).first()
            c = list(filter((lambda x: purpose in x.purposes and x.data == data),consents))
            a = r.get("attribute",r.get("ends", None))
            r = r["class"]
            c = c[0] if len(c) > 0 else None
            if  tmpmodel.get((p,r,d,c),None) != None and a != None:
                tmpmodel[(p,r,d,c)].append(a)
            else:
                tmpmodel[(p,r,d,c)] = [a] if a != None else []

    for k in tmpmodel.keys():
        (p,r,d,c) = k
        a = tmpmodel[k]
        newmodel.append((p,a,r,d,c))

    return render_template('privacy.html', consents=consents, model=newmodel)
    
@app.get('/add_consent/<string:pd>/<string:p>')
@login_required
# @secure(db,P([]))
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
# @secure(db,P([]))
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
    return render_template("main.html",user=current_user,security_violation=True)

@app.route('/publish', methods=['GET', 'POST'])
@login_required
#@secure(db,P(['PublishPaper']))
def publish():
    if request.method == 'POST':
        title = request.form.get('title')
        year = int(request.form.get('year'))
        coauthor_ids = [int(id) for id in request.form.getlist('coauthor_ids')]
        paper = Paper(title=title, year=year)
        db.session.add(paper)
        db.session.commit()

        for coauthor_id in coauthor_ids:
            coauthor = Researcher.query.get(coauthor_id)  
            if coauthor:
                new_authorship = authorship(authors=coauthor, papers=paper)
                db.session.add(new_authorship)
                db.session.commit()
        return redirect(url_for('main'))
    coauthors = Researcher.query.all()  
    return render_template('publish.html', coauthors=coauthors)

@app.route('/assignReviewer')
@login_required
@secure(db,P(['AssignReviewer']))
def assignReviewer():
    manuscripts = retrieveManuscripts()
    if len(manuscripts) == 0:
        return render_template("assign.html", noAssignment=True)
    else:
        # Get the first paper for assignment purpose
        manuscript = manuscripts[0]
        candidates = calculateConflicts(retrieveCandidateReviewers(), manuscript)
        return render_template("assign.html", noAssignment=False, manuscript = manuscript, candidates = candidates)

@app.route('/assign/<int:rid>/<int:pid>')
@login_required
@secure(db,P(['AssignReviewer']))
def assign(rid, pid):
    paper = Paper.query.get(pid)
    researcher = Researcher.query.get(rid)
    new_reviewship = reviewship(reviewers=researcher, reviews=paper)
    db.session.add(new_reviewship)
    db.session.commit()
    return redirect(url_for('main'))

def retrieveManuscripts():
    papers = Paper.query.all()
    manuscripts = []
    for p in papers:
        if not p.published and len(p.reviewers) < 3:
            manuscripts.append(p)
    return manuscripts

def retrieveCandidateReviewers():
    return Researcher.query.all()

def calculateConflicts(researchers, paper):
    candidates = []
    for r in researchers:
        if r not in paper.authors and paper not in r.reviews:
            candidates.append(r)
    return candidates

def calculate_recommendation(papers, researcher):
    recommendations = []
    authorships = researcher.papers
    
    for paper in papers:
        if not any(authorship.id == paper.id for authorship in authorships):
            recommendations.append(paper)
    
    return recommendations

def retrieve_recent_papers():
    return Paper.query.all()

@app.route('/recommendPapers')
@login_required
@secure(db,P(['RecommendPapers']))
def recommendPapers():
    papers = calculate_recommendation(retrieve_recent_papers(), current_user)
    return render_template("recommend.html", papers=papers)
