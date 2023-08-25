# Copyright (c) 2023 All Rights Reserved
# Generated code

from security_model import SecurityModel
from model import Action, Constraint
from enum import auto, Enum

# Security model

class MiniTwitPlus(SecurityModel):
    class Role(Enum):
        RegUser = auto()
        Visitor = auto()
        
        def isSubRole(self, obj):
            return (False)

        def __le__ (self,obj):
            if isinstance(obj,MiniTwitPlus.Role):
                if SecurityModel.closure == {}:
                    SecurityModel.close(MiniTwitPlus.Role)
                return self in SecurityModel.closure and obj in SecurityModel.closure[self]
            else:
                raise ValueError
    
    model = {Role.RegUser: {'Message': {Action.create: Constraint.fullAccess, 'pub_date': {Action.update: Constraint.fullAccess, Action.read: Constraint.fullAccess}, 'text': {Action.update: Constraint.fullAccess, Action.read: Constraint.fullAccess}}}}
    