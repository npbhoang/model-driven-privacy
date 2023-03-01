
'Models for HIPAA case study.\n\n    :synopsis: Schemas for health records.\n\n.. moduleauthor: Ariel Jacobs\n.. moduleauthor: Jean Yang <jeanyang@csail.mit.edu>\n'
from django.db.models import ManyToManyField, ForeignKey, OneToOneField, CharField, TextField, DateField, DateTimeField, IntegerField, FileField, BooleanField
from django.conf import settings
from jeevesdb.JeevesModel import JeevesModel as Model
from django.contrib.auth.models import User
from jeevesdb.JeevesModel import JeevesForeignKey as ForeignKey
from jeevesdb.JeevesModel import label_for
from datetime import date, timedelta
from sourcetrans.macro_module import macros
import JeevesLib
import csv
import os

class Address(Model):
    "Mailing address of a person's residency.\n    "
    Street = CharField(max_length=100, blank=True, null=True, help_text='Number and name of street')
    City = CharField(max_length=30, help_text='Name of City')
    State = CharField(max_length=20, help_text='Two-letter abbreviation for state')
    ZipCode = CharField(max_length=5, help_text='Zip Code')

    def String(self):
        'Returns a string representation of this address.\n\t\t    '
        return ((((((self.Street + '\n') + self.ZipCode) + ' ') + self.City) + ', ') + self.State)

    class Meta:
        db_table = 'Address'

class Individual(Model):
    'A single person who can be a patient to a covered entity, and might have\n    any/all other attributes of people.\n    '
    FirstName = CharField(max_length=1024, help_text='First name of patient')
    LastName = CharField(max_length=1024, help_text='Last name of patient')
    Email = CharField(max_length=1024, blank=True, null=True, help_text='Email of individual')
    Address = ForeignKey(Address, blank=True, null=True, help_text='Home address of patient, references an Address object.')
    BirthDate = DateField(blank=True, null=True, help_text='Date of birth of patient')
    Sex = CharField(max_length=6, blank=True, null=True, help_text='Birth sex of patient')
    SSN = CharField(max_length=9, blank=True, null=True, help_text='Government given SSN of patient')
    TelephoneNumber = CharField(max_length=10, blank=True, null=True, help_text='Phone number to reach patient')
    FaxNumber = CharField(max_length=10, blank=True, null=True, help_text='Fax number to reach patient')
    DriversLicenseNumber = CharField(max_length=20, blank=True, null=True, help_text="Driver's licence number of patient")
    Employer = CharField(max_length=50, blank=True, null=True, help_text='Company that employs patient')
    ReligiousAffiliation = CharField(max_length=100, blank=True, null=True, help_text='Self-described religious affiliation')

    class Meta:
        db_table = 'Individual'

    def Name(self):
        if ((self.FirstName == '') and (self.LastName == '')):
            return 'Unknown'
        else:
            return ((self.FirstName + ' ') + self.LastName)

    @staticmethod
    def jeeves_get_private_Address(individual):
        zipcode_file = open(os.path.join(settings.BASE_DIR, '2010ZipcodePopulation.csv'))
        reader = csv.reader(zipcode_file)
        zip_codes = {}
        reader.next()
        for row in reader:
            zip_codes[row[0]] = int(row[1])
        restricted_zip_codes = {}
        for code in zip_codes:
            if (code[:3] in restricted_zip_codes):
                restricted_zip_codes[code[:3]] += zip_codes[code]
            else:
                restricted_zip_codes[code[:3]] = zip_codes[code]
        zip_code = '00000'
        if (restricted_zip_codes[individual.Address.ZipCode[:3]] > 20000):
            zip_code = (individual.Address.ZipCode[:3] + '00')
        new_address = Address.objects.create(City=individual.Address.City, State=individual.Address.State, ZipCode=zip_code)
        return new_address

    @staticmethod
    def jeeves_get_private_Email(individual):
        return ''

    @staticmethod
    def jeeves_get_private_FirstName(individual):
        return ''

    @staticmethod
    def jeeves_get_private_LastName(individual):
        return ''

    @staticmethod
    def jeeves_get_private_BirthDate(individual):
        if (individual.BirthDate == None):
            return None
        return date(individual.BirthDate.year, 1, 1)

    @staticmethod
    def jeeves_get_private_SSN(individual):
        return ''

    @staticmethod
    def jeeves_get_private_TelephoneNumber(individual):
        return ''

    @staticmethod
    def jeeves_get_private_FaxNumber(individual):
        return ''

    @staticmethod
    def jeeves_get_private_DriversLicenseNumber(individual):
        return ''

    @staticmethod
    def jeeves_get_private_Employer(individual):
        return ''

    @staticmethod
    def jeeves_get_private_ReligiousAffiliation(individual):
        return ''

    @staticmethod
    @label_for('FirstName', 'LastName', 'Email', 'Address', 'BirthDate', 'SSN', 'TelephoneNumber', 'FaxNumber', 'DriversLicenseNumber', 'Employer')
    @JeevesLib.supports_jeeves
    def jeeves_restrict_Individuallabel1(individual, ctxt):
        sym2 = JeevesLib.Namespace({'individual':individual, 'ctxt':ctxt}, 'jeeves_restrict_Individuallabel1')
        sym2.sym = True
        sym2.sym1 = None
        sym2.sym1 = JeevesLib.jand(JeevesLib.supports_jeeves((lambda: (sym2.ctxt != None))), JeevesLib.supports_jeeves((lambda: JeevesLib.jfun(JeevesLib.jand, JeevesLib.supports_jeeves((lambda: (sym2.ctxt.profiletype == 1))), JeevesLib.supports_jeeves((lambda: (sym2.ctxt.individual == sym2.individual)))))))
        sym2.sym = False
        return sym2.sym1

    @staticmethod
    @label_for('ReligiousAffiliation')
    @JeevesLib.supports_jeeves
    def jeeves_restrict_Individuallabel_ForReligiousAffiliation(individual, ctxt):
        sym5 = JeevesLib.Namespace({'individual':individual, 'ctxt':ctxt}, 'jeeves_restrict_Individuallabel_ForReligiousAffiliation')
        sym5.sym3 = True
        sym5.sym4 = None
        ' Only individuals of profile type 1 can see religious affiliation.\n        '
        sym5.sym4 = JeevesLib.jand(JeevesLib.supports_jeeves((lambda: (sym5.ctxt != None))), JeevesLib.supports_jeeves((lambda: JeevesLib.jfun(JeevesLib.jand, JeevesLib.supports_jeeves((lambda: (sym5.ctxt.profiletype == 1))), JeevesLib.supports_jeeves((lambda: (sym5.ctxt.individual == sym5.individual)))))))
        sym5.sym3 = False
        return sym5.sym4

class BusinessAssociate(Model):
    'Persons or corporations that perform services for covered entities. They\n    may or may not be covered entities themselves.\n    '
    Name = CharField(max_length=1024, help_text='Business name of business associate')
    Covered = BooleanField(help_text='If the business associate is a covered entity')

    class Meta:
        db_table = 'BusinessAssociate'

class CoveredEntity(Model):
    'Health plan, health clearinghouse, or health care provider making\n    sensitive transactions. This includes hospitals.\n    '
    ein = CharField(max_length=10, blank=False, null=False, help_text='Government issued Employer Identification Number,             should be uniquely identifiable')
    name = CharField(max_length=1024, help_text="Entity's name")
    directory = ManyToManyField(Individual, through='HospitalVisit', help_text='Patients currently checked in to entity')
    associates = ManyToManyField(BusinessAssociate, through='BusinessAssociateAgreement', help_text='Business Associates that the entity uses.')

    class Meta:
        db_table = 'CoveredEntity'

class HospitalVisit(Model):
    UNDISCLOSED_LOCATION = 'Undisclosed location'
    "Patient's visit to a hospital for medical purposes\n    "
    patient = ForeignKey(Individual, help_text='Patient visiting')
    hospital = ForeignKey(CoveredEntity, related_name='Patients', help_text='Hospital visited')
    date_admitted = DateField(help_text='Date patient checked in to hospital')
    location = TextField(blank=True, null=True, help_text="Current location of patient within entity's grounds")
    condition = TextField(blank=True, null=True, help_text="Vague description of patient's condition")
    date_released = DateField(blank=True, null=True, help_text='Date patient checked out of hospital. Blank if patient             still in hospital')

    @staticmethod
    @label_for('location')
    @JeevesLib.supports_jeeves
    def jeeves_restrict_HospitalVisitlabel(visit, ctxt):
        sym8 = JeevesLib.Namespace({'visit':visit, 'ctxt':ctxt}, 'jeeves_restrict_HospitalVisitlabel')
        sym8.sym6 = True
        sym8.sym7 = None

        def sym9():
            sym8.sym7 = (sym8.visit.patient == sym8.ctxt.individual)
            sym8.sym6 = False

        def sym10():

            def sym11():
                sym8.sym7 = (sym8.visit.hospital == sym8.ctxt.entity)
                sym8.sym6 = False

            def sym12():

                def sym13():
                    sym8.sym7 = True
                    sym8.sym6 = False

                def sym14():
                    pass
                JeevesLib.jif((sym8.ctxt.profiletype == 6), sym13, sym14)

                def sym15():
                    pass

                def sym16():
                    pass
                JeevesLib.jif(sym8.sym6, sym15, sym16)
            JeevesLib.jif((sym8.ctxt.profiletype == 2), sym11, sym12)

            def sym17():
                pass

            def sym18():
                pass
            JeevesLib.jif(sym8.sym6, sym17, sym18)
        JeevesLib.jif((sym8.ctxt.profiletype == 1), sym9, sym10)

        def sym19():
            pass

        def sym20():
            pass
        JeevesLib.jif(sym8.sym6, sym19, sym20)
        return sym8.sym7

    @staticmethod
    def jeeves_get_private_location(individual):
        return HospitalVisit.UNDISCLOSED_LOCATION

    class Meta:
        db_table = 'HospitalVisit'
    '\n\t@staticmethod\n\tdef jeeves_get_private_Patient(individual):\n\t\treturn ""\n    '

class Treatment(Model):
    'Provided medical treatment, medication, or service.\n    '
    service = CharField(max_length=100, help_text='Code for medical service provided')
    date_performed = DateField(help_text='Date on which the service was performed')
    prescribing_entity = ForeignKey(CoveredEntity, null=True, related_name='Prescriptions', help_text='Entity that prescribed this service')
    performing_entity = ForeignKey(CoveredEntity, null=True, help_text='Entity that performed this service')
    patient = ForeignKey(Individual, null=True, help_text='Patient whom received this service')

    @staticmethod
    @label_for('patient')
    @JeevesLib.supports_jeeves
    def jeeves_restrict_Treatmentlabel(treatment, ctxt):
        sym23 = JeevesLib.Namespace({'treatment':treatment, 'ctxt':ctxt}, 'jeeves_restrict_Treatmentlabel')
        sym23.sym21 = True
        sym23.sym22 = None

        def sym24():
            sym23.sym22 = (sym23.treatment.patient == sym23.ctxt.individual)
            sym23.sym21 = False

        def sym25():

            def sym26():
                sym23.sym22 = (sym23.treatment.prescribing_entity == sym23.ctxt.entity)
                sym23.sym21 = False

            def sym27():
                pass
            JeevesLib.jif((sym23.ctxt.profiletype == 2), sym26, sym27)

            def sym28():
                pass

            def sym29():
                pass
            JeevesLib.jif(sym23.sym21, sym28, sym29)
        JeevesLib.jif((sym23.ctxt.profiletype == 1), sym24, sym25)

        def sym30():
            pass

        def sym31():
            pass
        JeevesLib.jif(sym23.sym21, sym30, sym31)
        return sym23.sym22

    @staticmethod
    def jeeves_get_private_patient(individual):
        return None

    class Meta:
        db_table = 'Treatment'

class Diagnosis(Model):
    'Recognition of health condition or situation by a medical professional.\n    '
    Manifestation = CharField(max_length=100, help_text='Code')
    Diagnosis = CharField(max_length=255, help_text='The details of how the disease has manifested.')
    DateRecognized = DateField(help_text='Date the diagnosis was made')
    RecognizingEntity = ForeignKey(CoveredEntity, help_text='Entity that made the diagnosis')
    Patient = ForeignKey(Individual, related_name='Diagnoses', null=True, help_text='Person to whom the diagnosis applies')

    class Meta:
        db_table = 'Diagnosis'
        "@label_for('Patient')\n\t@jeeves\n\tdef jeeves_restrict_Diagnosislabel(diagnosis, ctxt):\n\t\tif ctxt.type==1:\n\t\t\treturn diagnosis.Patient==ctxt.individual\n\t\telif ctxt.type==2:\n\t\t\treturn diagnosis.RecognizingEntity==ctxt.entity\n\t@staticmethod\n\tdef jeeves_get_private_Patient(individual):\n\t\treturn None"

class InformationTransferSet(Model):
    'Collection of private information that can be shared\n    '

    class Meta:
        db_table = 'InformationTransferSet'

class TreatmentTransfer(Model):
    'Datum about treatment offered and performed on patients\n    '
    Set = ForeignKey(InformationTransferSet, related_name='Treatments', help_text='Data set transferred')
    Treatment = ForeignKey(Treatment, help_text='Treatment in the dataset')

    class Meta:
        db_table = 'TreatmentTransfer'

class DiagnosisTransfer(Model):
    'Datum about diagnoses made about patients\n    '
    Set = ForeignKey(InformationTransferSet, related_name='Diagnoses', help_text='Data set transferred')
    Diagnosis = ForeignKey(Diagnosis, help_text='Diagnosis in the dataset')

    class Meta:
        db_table = 'DiagnosisTransfer'

class HospitalVisitTransfer(Model):
    "Datum about patient's visiting a hospital\n    "
    Set = ForeignKey(InformationTransferSet, related_name='Visits', help_text='Data set transferred')
    Visit = ForeignKey(HospitalVisit, help_text='Hospital visit in the dataset')

    class Meta:
        db_table = 'HospitalVisitTransfer'

class BusinessAssociateAgreement(Model):
    "Agreement between a business associate and a covered entity where \n    the covered entity gives the business associate its data,\n    and the business associate completes the entity's transactions by standard\n    "
    BusinessAssociate = ForeignKey(BusinessAssociate, related_name='Associations', help_text='Business Associate working for the entity')
    CoveredEntity = ForeignKey(CoveredEntity, related_name='Associations', help_text='Covered Entity hiring the business associate')
    SharedInformation = OneToOneField(InformationTransferSet, help_text='Information shared from covered entity to business         associate')
    Purpose = TextField(blank=True, null=True, help_text='Purpose business associate serves for covered entity')

    class Meta:
        db_table = 'BusinessAssociateAgreement'

    @staticmethod
    def jeeves_get_private_SharedInformation(agreement):
        return None

    @staticmethod
    @label_for('SharedInformation')
    @JeevesLib.supports_jeeves
    def jeeves_restrict_BusinessAssociateAgreementlabel(agreement, profile):
        sym34 = JeevesLib.Namespace({'agreement':agreement, 'profile':profile}, 'jeeves_restrict_BusinessAssociateAgreementlabel')
        sym34.sym32 = True
        sym34.sym33 = None
        sym34.sym33 = JeevesLib.jor(JeevesLib.supports_jeeves((lambda: (sym34.agreement.CoveredEntity == sym34.profile.entity))), JeevesLib.supports_jeeves((lambda: (sym34.agreement.BusinessAssociate == sym34.profile.associate))))
        sym34.sym32 = False
        return sym34.sym33

class Transaction(Model):
    'A defined standard transaction between covered entitities.\n\n    Attributes:\n    Standard - Transaction Code: ICS-10-PCS, HCPCS, e.g.\n    FirstParty, SecondParty - Covered entities performing the transaction\n    SharedInformation - Information transferred between the parties to fulfill the transaction.\n    '
    Standard = CharField(max_length=100, help_text='Standard that the transaction abides by')
    FirstParty = ForeignKey(CoveredEntity, related_name='SomeTransactions', help_text='First Covered Entity transferring data')
    SecondParty = ForeignKey(CoveredEntity, related_name='MoreTransactions', help_text='Second Covered Entity transferring data')
    SharedInformation = ForeignKey(InformationTransferSet, help_text='Data shared from one entity to another')
    DateRequested = DateField(help_text='Date the data transfer was requested')
    DateResponded = DateField(help_text='Date the data transfer was responded         to')
    Purpose = TextField(blank=True, null=True, help_text='Purpose for the data transfer')

    class Meta:
        db_table = 'Transaction'

    @label_for('Standard')
    @label_for('FirstParty')
    @label_for('SecondParty')
    @label_for('Purpose')
    @JeevesLib.supports_jeeves
    def jeeves_restrict_Transactionlabel(transaction, ctxt):
        sym37 = JeevesLib.Namespace({'transaction':transaction, 'ctxt':ctxt}, 'jeeves_restrict_Transactionlabel')
        sym37.sym35 = True
        sym37.sym36 = None

        def sym38():
            sym37.sym36 = True
            sym37.sym35 = False

        def sym39():
            sym37.sym36 = JeevesLib.jor(JeevesLib.supports_jeeves((lambda: (sym37.transaction.FirstParty == sym37.ctxt.entity))), JeevesLib.supports_jeeves((lambda: (transactionn.SecondParty == sym37.ctxt.entity))))
            sym37.sym35 = False
        JeevesLib.jif((sym37.ctxt.type == 2), sym38, sym39)

        def sym40():
            pass

        def sym41():
            pass
        JeevesLib.jif(sym37.sym35, sym40, sym41)
        return sym37.sym36

    @staticmethod
    def jeeves_get_private_Standard(transaction):
        return ''

    @staticmethod
    def jeeves_get_private_Purpose(transaction):
        return ''

    @staticmethod
    def jeeves_get_private_FirstParty(transaction):
        return None

    @staticmethod
    def jeeves_get_private_SecondParty(transaction):
        return None

class PersonalRepresentative(Model):
    'Relationship of a person who can make medical decisions for another.\n    '
    Dependent = ForeignKey(Individual, help_text='Patient for whom decisions are made.')
    Representative = ForeignKey(Individual, related_name='Dependents', help_text='Individual making decisions for another.')
    Parent = BooleanField(help_text='If the representative has the right to         be the representative because of a parental status.')

    class Meta:
        db_table = 'PersonalRepresentative'

class UserProfile(Model):
    'Information about a user of the website.\n    '
    username = CharField(max_length=1024)
    email = CharField(max_length=1024, help_text="The user's email address")
    profiletype = IntegerField(help_text='Type of body this user is about.         0=None, 1=Individual, 2=CoveredEntity, 3=BusinessAssociate,         4=Government, 5=Research, 6=Clergy')
    name = CharField(max_length=1024, help_text="The user's name. Not sure if this is ever needed")
    entity = ForeignKey(CoveredEntity, blank=True, null=True, help_text='The covered entity this user represents')
    associate = ForeignKey(BusinessAssociate, blank=True, null=True, help_text='The business associate this user represents')
    individual = ForeignKey(Individual, blank=True, null=True, help_text='The individual this user represents')

    @staticmethod
    def jeeves_get_private_email(user):
        return ''

    @staticmethod
    @label_for('email')
    @JeevesLib.supports_jeeves
    def jeeves_restrict_userprofilelabel(user, ctxt):
        sym44 = JeevesLib.Namespace({'user':user, 'ctxt':ctxt}, 'jeeves_restrict_userprofilelabel')
        sym44.sym42 = True
        sym44.sym43 = None
        sym44.sym43 = (sym44.user == sym44.ctxt)
        sym44.sym42 = False
        return sym44.sym43

    class Meta:
        db_table = 'UserProfile'
from django.dispatch import receiver
from django.db.models.signals import post_syncdb
import sys
current_module = sys.modules[__name__]

@receiver(post_syncdb, sender=current_module)
def dbSynced(sender, **kwargs):
    if settings.DEBUG:
        execfile(os.path.join(settings.BASE_DIR, '..', 'sampleData.py'))