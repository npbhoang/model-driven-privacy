from model import Action, Constraint
from enum import auto, Enum
from privacy_model import PrivacyModel


class ConfMSPrivacyModel(PrivacyModel):

    # Extensible model (default: nothing declared)

    class Purpose(Enum):
        PublishPaper = auto()
        AssignReviewer = auto()
        RecommendPapers = auto()
        
        
    model = [(Purpose.AssignReviewer, None, [{'class': 'Researcher', 'ends': 'authors'}, {'class': 'Researcher', 'attribute': 'name'}, {'class': 'Researcher', 'ends': 'advisers'}, {'class': 'Researcher', 'ends': 'reviews'}], Constraint.fullAccess, 'true'), (Purpose.PublishPaper, None, [{'class': 'Researcher', 'attribute': 'name'}], Constraint.fullAccess, 'true'), (Purpose.RecommendPapers, None, [{'class': 'Researcher', 'ends': 'authors'}, {'class': 'Researcher', 'attribute': 'name'}], lambda caller, self, *x, **y: self.student, 'you are a student')]