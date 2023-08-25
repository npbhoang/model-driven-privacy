from model import Action, Constraint
from enum import auto, Enum
from privacy_model import PrivacyModel


class MiniTwitPlusPrivacyModel(PrivacyModel):

    # Extensible model (default: nothing declared)

    class Purpose(Enum):
        DisplayPublicTimeline = auto()
        GenerateRelevantMarketingEntities = auto()
        DisplayRelevantPosts = auto()
        
        
    model = [(Purpose.GenerateRelevantMarketingEntities, None, [{'class': 'User', 'attribute': 'gender'}, {'class': 'User', 'attribute': 'age'}], Constraint.fullAccess, 'true'), (Purpose.DisplayPublicTimeline, None, [{'class': 'User', 'ends': 'follows'}], Constraint.fullAccess, 'true')]