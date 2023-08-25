from model import Action, Constraint
from enum import auto, Enum
from privacy_model import PrivacyModel


class HipaaPrivacyModel(PrivacyModel):

    # Extensible model (default: nothing declared)

    class Purpose(Enum):
        Indexing = auto()
        
        
    model = [(Purpose.Indexing, None, [{'class': 'userprofile', 'attribute': 'name'}], Constraint.fullAccess, 'true')]