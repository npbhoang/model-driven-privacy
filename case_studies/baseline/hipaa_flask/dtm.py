# Copyright (c) 2023 All Rights Reserved
# Generated code

from application import app
from flask_sqlalchemy import SQLAlchemy
from flask_user import UserMixin, current_user
from instrumentation import Secure
from stm import Hipaa
from ptm import HipaaPrivacyModel


db = SQLAlchemy()

# ROLES
# VISITOR = "VISITOR" # corresponds to current_user.is_authenticated == False
Normal = "Normal"
Visitor = "Visitor"
# NONE and SYSTEM roles are not needed explicitly

# PURPOSES
Indexing = "Indexing"



with app.app_context():

    # Association tables
    consentedpurposes = db.Table('consentedpurposes',
            db.Column('consent_id', db.Integer, db.ForeignKey('consent.id'), nullable=False, primary_key=True),
            db.Column('purpose_id', db.Integer, db.ForeignKey('purpose.id'), nullable=False, primary_key=True)
    )
    
    dependent = db.Table('dependent',
            db.Column('personalrepresentative_id', db.Integer, db.ForeignKey('personalrepresentative.id'), nullable=False, primary_key=True),
            db.Column('individual_id', db.Integer, db.ForeignKey('individual.id'), nullable=False, primary_key=True)
    )
    
    
    representative = db.Table('representative',
            db.Column('personalrepresentative_id', db.Integer, db.ForeignKey('personalrepresentative.id'), nullable=False, primary_key=True),
            db.Column('individual_id', db.Integer, db.ForeignKey('individual.id'), nullable=False, primary_key=True)
    )
    
    
    individualprofile = db.Table('individualprofile',
            db.Column('individual_id', db.Integer, db.ForeignKey('individual.id'), nullable=False, primary_key=True),
            db.Column('userprofile_id', db.Integer, db.ForeignKey('userprofile.id'), nullable=False, primary_key=True)
    )
    
    
    individualaddress = db.Table('individualaddress',
            db.Column('individual_id', db.Integer, db.ForeignKey('individual.id'), nullable=False, primary_key=True),
            db.Column('address_id', db.Integer, db.ForeignKey('address.id'), nullable=False, primary_key=True)
    )
    
    
    patientship = db.Table('patientship',
            db.Column('individual_id', db.Integer, db.ForeignKey('individual.id'), nullable=False, primary_key=True),
            db.Column('hospitalvisit_id', db.Integer, db.ForeignKey('hospitalvisit.id'), nullable=False, primary_key=True)
    )
    
    
    individualdiagnosis = db.Table('individualdiagnosis',
            db.Column('individual_id', db.Integer, db.ForeignKey('individual.id'), nullable=False, primary_key=True),
            db.Column('diagnosis_id', db.Integer, db.ForeignKey('diagnosis.id'), nullable=False, primary_key=True)
    )
    
    
    diagnosistransfer = db.Table('diagnosistransfer',
            db.Column('informationtransferset_id', db.Integer, db.ForeignKey('informationtransferset.id'), nullable=False, primary_key=True),
            db.Column('diagnosis_id', db.Integer, db.ForeignKey('diagnosis.id'), nullable=False, primary_key=True)
    )
    
    
    individualtreatment = db.Table('individualtreatment',
            db.Column('individual_id', db.Integer, db.ForeignKey('individual.id'), nullable=False, primary_key=True),
            db.Column('treatment_id', db.Integer, db.ForeignKey('treatment.id'), nullable=False, primary_key=True)
    )
    
    
    treatmenttransfer = db.Table('treatmenttransfer',
            db.Column('informationtransferset_id', db.Integer, db.ForeignKey('informationtransferset.id'), nullable=False, primary_key=True),
            db.Column('treatment_id', db.Integer, db.ForeignKey('treatment.id'), nullable=False, primary_key=True)
    )
    
    
    hospitalcoveredentity = db.Table('hospitalcoveredentity',
            db.Column('hospitalvisit_id', db.Integer, db.ForeignKey('hospitalvisit.id'), nullable=False, primary_key=True),
            db.Column('coveredentity_id', db.Integer, db.ForeignKey('coveredentity.id'), nullable=False, primary_key=True)
    )
    
    
    firstcoveredparty = db.Table('firstcoveredparty',
            db.Column('coveredentity_id', db.Integer, db.ForeignKey('coveredentity.id'), nullable=False, primary_key=True),
            db.Column('transaction_id', db.Integer, db.ForeignKey('transaction.id'), nullable=False, primary_key=True)
    )
    
    
    secondcveredparty = db.Table('secondcveredparty',
            db.Column('coveredentity_id', db.Integer, db.ForeignKey('coveredentity.id'), nullable=False, primary_key=True),
            db.Column('transaction_id', db.Integer, db.ForeignKey('transaction.id'), nullable=False, primary_key=True)
    )
    
    
    individualcoveredentity = db.Table('individualcoveredentity',
            db.Column('coveredentity_id', db.Integer, db.ForeignKey('coveredentity.id'), nullable=False, primary_key=True),
            db.Column('individual_id', db.Integer, db.ForeignKey('individual.id'), nullable=False, primary_key=True)
    )
    
    

    # ENTITIES
    
    # User class
    @Secure(Hipaa,HipaaPrivacyModel)
    class userprofile(db.Model,UserMixin):

        #Attributes
        id = db.Column(db.Integer, primary_key=True)
        active = db.Column('is_active', db.Boolean(), nullable=False, server_default='1')
        roles = db.relationship('Role', secondary='user_roles')
        username = db.Column(db.String(100, collation='NOCASE'), nullable=False, unique=True)
        password = db.Column(db.String(255), nullable=False, server_default='')
        email = db.Column(db.String(100, collation="NOCASE"))
        profiletype = db.Column(db.Integer)
        name = db.Column(db.String(100, collation="NOCASE"))
        
        # Association ends
        individual = db.relationship('individual', secondary=individualprofile, lazy='subquery', back_populates='profile')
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
        user_id = db.Column(db.Integer(), db.ForeignKey('userprofile.id'), unique=True)
        role_id = db.Column(db.Integer(), db.ForeignKey('role.id'))
    
    
    @Secure(Hipaa,HipaaPrivacyModel)
    class individual(db.Model):

        # Attributes
        id = db.Column(db.Integer, primary_key=True)
        firstname = db.Column(db.String(100, collation="NOCASE"))
        lastname = db.Column(db.String(100, collation="NOCASE"))
        email = db.Column(db.String(100, collation="NOCASE"))
        birthdate = db.Column(db.Integer)
        sex = db.Column(db.String(100, collation="NOCASE"))
        ssn = db.Column(db.String(100, collation="NOCASE"))
        telephonenumber = db.Column(db.String(100, collation="NOCASE"))
        faxnumber = db.Column(db.String(100, collation="NOCASE"))
        driverlicensenumber = db.Column(db.String(100, collation="NOCASE"))
        employer = db.Column(db.String(100, collation="NOCASE"))
        religiousaffiliation = db.Column(db.String(100, collation="NOCASE"))
        
        # Association ends
        depend = db.relationship('personalrepresentative', secondary=dependent, lazy='subquery', back_populates='dependents')
        represent = db.relationship('personalrepresentative', secondary=representative, lazy='subquery', back_populates='representee')
        profile = db.relationship('userprofile', secondary=individualprofile, lazy='subquery', back_populates='individual')
        hospitalvisit = db.relationship('hospitalvisit', secondary=patientship, lazy='subquery', back_populates='individual')
        treatment = db.relationship('treatment', secondary=individualtreatment, lazy='subquery', back_populates='individual')
        entity = db.relationship('coveredentity', secondary=individualcoveredentity, lazy='subquery', back_populates='individual')
        owner_id = db.Column(db.Integer, db.ForeignKey('userprofile.id'), nullable=False)
        owner = db.relationship('userprofile', foreign_keys=owner_id, backref='personal')
        def __init__(self, **kwargs):
            super(individual, self).__init__(**kwargs)
            self.owner=current_user
            db.session.commit()
        
    
    
    @Secure(Hipaa,HipaaPrivacyModel)
    class personalrepresentative(db.Model):

        # Attributes
        id = db.Column(db.Integer, primary_key=True)
        parent = db.Column(db.Boolean)
        
        # Association ends
        dependents = db.relationship('individual', secondary=dependent, lazy='subquery', back_populates='depend')
        representee = db.relationship('individual', secondary=representative, lazy='subquery', back_populates='represent')
        
    
    
    
    
    
    
    
    
    @Secure(Hipaa,HipaaPrivacyModel)
    class address(db.Model):

        # Attributes
        id = db.Column(db.Integer, primary_key=True)
        street = db.Column(db.String(100, collation="NOCASE"))
        city = db.Column(db.String(100, collation="NOCASE"))
        state = db.Column(db.String(100, collation="NOCASE"))
        zipcode = db.Column(db.String(100, collation="NOCASE"))
        
        # Association ends
        
    
    
    
    
    @Secure(Hipaa,HipaaPrivacyModel)
    class hospitalvisit(db.Model):

        # Attributes
        id = db.Column(db.Integer, primary_key=True)
        date_admitted = db.Column(db.Integer)
        location = db.Column(db.String(100, collation="NOCASE"))
        condition = db.Column(db.String(100, collation="NOCASE"))
        date_released = db.Column(db.Integer)
        
        # Association ends
        individual = db.relationship('individual', secondary=patientship, lazy='subquery', back_populates='hospitalvisit')
        coveredentity = db.relationship('coveredentity', secondary=hospitalcoveredentity, lazy='subquery', back_populates='cover')
        
    
    
    @Secure(Hipaa,HipaaPrivacyModel)
    class coveredentity(db.Model):

        # Attributes
        id = db.Column(db.Integer, primary_key=True)
        ein = db.Column(db.String(100, collation="NOCASE"))
        name = db.Column(db.String(100, collation="NOCASE"))
        
        # Association ends
        cover = db.relationship('hospitalvisit', secondary=hospitalcoveredentity, lazy='subquery', back_populates='coveredentity')
        firstcoveredtransaction = db.relationship('transaction', secondary=firstcoveredparty, lazy='subquery', back_populates='firstparty')
        secondcoveredtransaction = db.relationship('transaction', secondary=secondcveredparty, lazy='subquery', back_populates='secondparty')
        individual = db.relationship('individual', secondary=individualcoveredentity, lazy='subquery', back_populates='entity')
        
    
    
    
    
    @Secure(Hipaa,HipaaPrivacyModel)
    class informationtransferset(db.Model):

        # Attributes
        id = db.Column(db.Integer, primary_key=True)
        
        # Association ends
        diagnosis = db.relationship('diagnosis', secondary=diagnosistransfer, lazy='subquery', back_populates='informationtransferset')
        treatment = db.relationship('treatment', secondary=treatmenttransfer, lazy='subquery', back_populates='informationtransferset')
        
    
    
    @Secure(Hipaa,HipaaPrivacyModel)
    class diagnosis(db.Model):

        # Attributes
        id = db.Column(db.Integer, primary_key=True)
        manifestation = db.Column(db.String(100, collation="NOCASE"))
        diagnosis = db.Column(db.String(100, collation="NOCASE"))
        date_regcognized = db.Column(db.Integer)
        
        # Association ends
        informationtransferset = db.relationship('informationtransferset', secondary=diagnosistransfer, lazy='subquery', back_populates='diagnosis')
        
    
    
    
    
    
    
    @Secure(Hipaa,HipaaPrivacyModel)
    class treatment(db.Model):

        # Attributes
        id = db.Column(db.Integer, primary_key=True)
        service = db.Column(db.String(100, collation="NOCASE"))
        dateperformed = db.Column(db.Integer)
        
        # Association ends
        individual = db.relationship('individual', secondary=individualtreatment, lazy='subquery', back_populates='treatment')
        informationtransferset = db.relationship('informationtransferset', secondary=treatmenttransfer, lazy='subquery', back_populates='treatment')
        
    
    
    
    
    
    
    
    
    @Secure(Hipaa,HipaaPrivacyModel)
    class transaction(db.Model):

        # Attributes
        id = db.Column(db.Integer, primary_key=True)
        standard = db.Column(db.String(100, collation="NOCASE"))
        daterequested = db.Column(db.Integer)
        dateresponded = db.Column(db.Integer)
        purpose = db.Column(db.String(100, collation="NOCASE"))
        
        # Association ends
        firstparty = db.relationship('coveredentity', secondary=firstcoveredparty, lazy='subquery', back_populates='firstcoveredtransaction')
        secondparty = db.relationship('coveredentity', secondary=secondcveredparty, lazy='subquery', back_populates='secondcoveredtransaction')
        
    
    
    
    
    
    
    
    
    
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
        user_id = db.Column(db.Integer, db.ForeignKey('userprofile.id'), nullable=False)
        user = db.relationship('userprofile', foreign_keys=user_id, backref='consents')
        data_id = db.Column(db.Integer, db.ForeignKey('personal_data.id'), nullable=False)
        data = db.relationship('PersonalData', foreign_keys=data_id)
        purposes = db.relationship('Purpose', secondary=consentedpurposes, lazy='subquery')#, back_populates='consents')

