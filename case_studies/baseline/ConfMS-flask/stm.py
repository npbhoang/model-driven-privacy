# Copyright (c) 2023 All Rights Reserved
# Generated code

from security_model import SecurityModel
from model import Action, Constraint
from enum import auto, Enum

class FullAccess(SecurityModel):
    @classmethod
    def permit(cls, r, attr, act, self, caller, value=None):
        def __securitycheck__():
            return True
        return __securitycheck__()


# Security model

class ConfMS(SecurityModel):
    class Role(Enum):
        Chair = auto()
        PC = auto()
        Normal = auto()
        Visitor = auto()
        
        def isSubRole(self, obj):
            return (self == self.PC and obj == self.Chair or 
                    self == self.Normal and obj == self.PC or 
                    False)

        def __le__ (self,obj):
            if isinstance(obj,ConfMS.Role):
                if SecurityModel.closure == {}:
                    SecurityModel.close(ConfMS.Role)
                return self in SecurityModel.closure and obj in SecurityModel.closure[self]
            else:
                raise ValueError
    
    model = {Role.Normal: {'Researcher': {'name': {Action.read: Constraint.fullAccess}}, 'Paper': {Action.create: Constraint.fullAccess, 'title': {Action.update: Constraint.fullAccess, Action.read: Constraint.fullAccess}, 'year': {Action.update: Constraint.fullAccess, Action.read: Constraint.fullAccess}}}}
    