# Copyright (c) 2023 All Rights Reserved
# Generated code

from application import app
from flask_sqlalchemy import SQLAlchemy
from flask_user import UserMixin, current_user
from instrumentation import Secure
from stm import MiniTwitPlus
from ptm import MiniTwitPlusPrivacyModel


db = SQLAlchemy()

# ROLES
# VISITOR = "VISITOR" # corresponds to current_user.is_authenticated == False
RegUser = "RegUser"
Visitor = "Visitor"
# NONE and SYSTEM roles are not needed explicitly

# PURPOSES
DisplayPublicTimeline = "DisplayPublicTimeline"
GenerateRelevantMarketingEntities = "GenerateRelevantMarketingEntities"
DisplayRelevantPosts = "DisplayRelevantPosts"



with app.app_context():

    # Association tables
    consentedpurposes = db.Table('consentedpurposes',
            db.Column('consent_id', db.Integer, db.ForeignKey('consent.id'), nullable=False, primary_key=True),
            db.Column('purpose_id', db.Integer, db.ForeignKey('purpose.id'), nullable=False, primary_key=True)
    )
    
    authorship = db.Table('authorship',
            db.Column('user_id', db.Integer, db.ForeignKey('user.id'), nullable=False, primary_key=True),
            db.Column('message_id', db.Integer, db.ForeignKey('message.id'), nullable=False, primary_key=True)
    )
    
    
    follow = db.Table('follow',
            db.Column('follows_id', db.Integer, db.ForeignKey('user.id'), nullable=False, primary_key=True),
            db.Column('followers_id', db.Integer, db.ForeignKey('user.id'), nullable=False, primary_key=True)
    )
    
    

    # ENTITIES
    
    # User class
    @Secure(MiniTwitPlus,MiniTwitPlusPrivacyModel)
    class User(db.Model,UserMixin):

        #Attributes
        id = db.Column(db.Integer, primary_key=True)
        active = db.Column('is_active', db.Boolean(), nullable=False, server_default='1')
        roles = db.relationship('Role', secondary='user_roles')
        username = db.Column(db.String(100, collation='NOCASE'), nullable=False, unique=True)
        password = db.Column(db.String(255), nullable=False, server_default='')
        email = db.Column(db.String(100, collation="NOCASE"))
        age = db.Column(db.Integer)
        gender = db.Column(db.String(100, collation="NOCASE"))
        
        # Association ends
        messages = db.relationship('Message', secondary=authorship, lazy='subquery', back_populates='author')
        followers = db.relationship('User', secondary=follow, primaryjoin=id == follow.c.follows_id, secondaryjoin=id == follow.c.followers_id, lazy='subquery', back_populates='follows')
        follows = db.relationship('User', secondary=follow, primaryjoin=id == follow.c.followers_id, secondaryjoin=id == follow.c.follows_id, lazy='subquery', back_populates='followers')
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
        user_id = db.Column(db.Integer(), db.ForeignKey('user.id'), unique=True)
        role_id = db.Column(db.Integer(), db.ForeignKey('role.id'))
    
    
    @Secure(MiniTwitPlus,MiniTwitPlusPrivacyModel)
    class Message(db.Model):

        # Attributes
        id = db.Column(db.Integer, primary_key=True)
        text = db.Column(db.String(100, collation="NOCASE"))
        pub_date = db.Column(db.Integer)
        
        # Association ends
        author = db.relationship('User', secondary=authorship, lazy='subquery', back_populates='messages')
        
    
    
    
    
    
    
    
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
        user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
        user = db.relationship('User', foreign_keys=user_id, backref='consents')
        data_id = db.Column(db.Integer, db.ForeignKey('personal_data.id'), nullable=False)
        data = db.relationship('PersonalData', foreign_keys=data_id)
        purposes = db.relationship('Purpose', secondary=consentedpurposes, lazy='subquery')#, back_populates='consents')

