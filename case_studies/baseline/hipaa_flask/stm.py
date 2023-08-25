# Copyright (c) 2023 All Rights Reserved
# Generated code

from security_model import SecurityModel
from model import Action, Constraint
from enum import auto, Enum

# Security model

class Hipaa(SecurityModel):
    class Role(Enum):
        Normal = auto()
        Visitor = auto()
        
        def isSubRole(self, obj):
            return (False)

        def __le__ (self,obj):
            if isinstance(obj,Hipaa.Role):
                if SecurityModel.closure == {}:
                    SecurityModel.close(Hipaa.Role)
                return self in SecurityModel.closure and obj in SecurityModel.closure[self]
            else:
                raise ValueError
    
    model = {Role.Normal: {'userprofile': {'name': {Action.read: Constraint.fullAccess}}}}
    