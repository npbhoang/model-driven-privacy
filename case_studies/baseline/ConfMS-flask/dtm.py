# Copyright (c) 2023 All Rights Reserved
# Generated code

from application import app
from flask_sqlalchemy import SQLAlchemy
from flask_user import UserMixin, current_user
from instrumentation import Secure
from stm import ConfMS
from ptm import ConfMSPrivacyModel


db = SQLAlchemy()

# ROLES
# VISITOR = "VISITOR" # corresponds to current_user.is_authenticated == False
Chair = "Chair"
PC = "PC"
Normal = "Normal"
Visitor = "Visitor"
# NONE and SYSTEM roles are not needed explicitly

# PURPOSES
PublishPaper = "PublishPaper"
AssignReviewer = "AssignReviewer"
RecommendPapers = "RecommendPapers"



with app.app_context():

    # Associations
    consentedpurposes = db.Table('consentedpurposes',
            db.Column('consent_id', db.Integer, db.ForeignKey('consent.id'), nullable=False, primary_key=True),
            db.Column('purpose_id', db.Integer, db.ForeignKey('purpose.id'), nullable=False, primary_key=True)
    )
    
    class authorship(db.Model):
            
        id = db.Column(db.Integer, primary_key=True)
        authors_id = db.Column(db.Integer(), db.ForeignKey('researcher.id'), unique=True)
        papers_id = db.Column(db.Integer(), db.ForeignKey('paper.id'), unique=True)
        authors = db.relationship('Researcher', back_populates='authorship', uselist=False)
        papers = db.relationship('Paper', back_populates='authorship', uselist=False)
    
    
    class advisorship(db.Model):
        
        id = db.Column(db.Integer, primary_key=True)
        advisers_id = db.Column(db.Integer(), db.ForeignKey('researcher.id'), unique=True)
        students_id = db.Column(db.Integer(), db.ForeignKey('researcher.id'), unique=True)
    
    
    
    class reviewship(db.Model):
            
        id = db.Column(db.Integer, primary_key=True)
        reviewers_id = db.Column(db.Integer(), db.ForeignKey('researcher.id'), unique=True)
        reviews_id = db.Column(db.Integer(), db.ForeignKey('paper.id'), unique=True)
        reviewers = db.relationship('Researcher', back_populates='reviewship', uselist=False)
        reviews = db.relationship('Paper', back_populates='reviewship', uselist=False)
    
    

    # ENTITIES
    
    @Secure(ConfMS,ConfMSPrivacyModel)
    class Paper(db.Model):

        # Attributes
        id = db.Column(db.Integer, primary_key=True)
        title = db.Column(db.String(100, collation="NOCASE"))
        year = db.Column(db.Integer)
        published = db.Column(db.Boolean)
        
        # Association ends
        authorship = db.relationship('authorship', back_populates='papers')
        @property
        def authors(self):
            return [x.authors for x in self.authorship]
        reviewship = db.relationship('reviewship', back_populates='reviews')
        @property
        def reviewers(self):
            return [x.reviewers for x in self.reviewship]
        
    
    
    # User class
    @Secure(ConfMS,ConfMSPrivacyModel)
    class Researcher(db.Model,UserMixin):

        #Attributes
        id = db.Column(db.Integer, primary_key=True)
        active = db.Column('is_active', db.Boolean(), nullable=False, server_default='1')
        roles = db.relationship('Role', secondary='user_roles')
        username = db.Column(db.String(100, collation='NOCASE'), nullable=False, unique=True)
        password = db.Column(db.String(255), nullable=False, server_default='')
        name = db.Column(db.String(100, collation="NOCASE"))
        student = db.Column(db.Boolean)
        
        # Association ends
        authorship = db.relationship('authorship', back_populates='authors')
        @property
        def papers(self):
            return [x.papers for x in self.authorship]
        students = db.relationship('Researcher',
                                 secondary='advisorship',
                                 primaryjoin=id==advisorship.advisers_id,
                                 secondaryjoin=id==advisorship.students_id,
                                 back_populates='advisers')

        advisers = db.relationship('Researcher',
                                 secondary='advisorship',
                                 primaryjoin=id==advisorship.students_id,
                                 secondaryjoin=id==advisorship.advisers_id,
                                 back_populates='students')
        reviewship = db.relationship('reviewship', back_populates='reviewers')
        @property
        def reviews(self):
            return [x.reviews for x in self.reviewship]
        @property
        def owner(self):
            return self
        @property
        def role(self):
            return self.roles[0]
        
        @role.setter
        def role(self,r):
            self.roles = [r]
        
        @property
        def is_authenticated(self):
            return True
        
        def __eq__(self, obj):
            return isinstance(obj,UserMixin) and self.id == obj.id

    class Role(db.Model):
        id = db.Column(db.Integer(), primary_key=True)
        name = db.Column(db.String(50), unique=True)

    class UserRoles(db.Model):
        id = db.Column(db.Integer(), primary_key=True)
        user_id = db.Column(db.Integer(), db.ForeignKey('researcher.id'), unique=True)
        role_id = db.Column(db.Integer(), db.ForeignKey('role.id'))
    
    
    
    
    
    
    
    
    
    class Purpose(db.Model):
        id = db.Column(db.Integer(), primary_key=True)
        name = db.Column(db.String(50), unique=True)
        parent_id = db.Column(db.Integer, db.ForeignKey('purpose.id'))
        subpurposes = db.relationship('Purpose')

        def get_subpurposes(self):
            if self.subpurposes == []:
                return self.name
            else:
                ret = []
                for sp in self.subpurposes:
                    ret += sp.all()
                return ret

        # consents = db.relationship('Consent', secondary=consentedpurposes, lazy='subquery',
        # back_populates='purposes')
        
    class PersonalData(db.Model):
        id = db.Column(db.Integer(), primary_key=True)
        name = db.Column(db.String(50), unique=True)

    class Consent(db.Model):
        id = db.Column(db.Integer(), primary_key=True)
        user_id = db.Column(db.Integer, db.ForeignKey('researcher.id'), nullable=False)
        user = db.relationship('Researcher', foreign_keys=user_id, backref='consents')
        data_id = db.Column(db.Integer, db.ForeignKey('personal_data.id'), nullable=False)
        data = db.relationship('PersonalData', foreign_keys=data_id)
        purposes = db.relationship('Purpose', secondary=consentedpurposes, lazy='subquery')#, back_populates='consents')

