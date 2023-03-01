using {{ projectname }}.Data;
using {{ projectname }}.Models;
using System.Security.Claims;

namespace {{ projectname }}.Privacy
{
    public class PrivacyEnforcer
    {
        public static Stack<Purpose> actualPurposes = new Stack<Purpose>();

        public static void push(string purpose)
        {
            List<Purpose> purposes = Context.context.Purpose.Where(p => p.name == purpose).ToList();
            foreach(Purpose p in purposes)
            {
                actualPurposes.Push(p);
            }
        }

        public static void pop()
        {
            actualPurposes.Pop();
        }

        public static void PrivacyCheck(Object o)
        {
            for (int i = 0; i < actualPurposes.Count; i++)
            {
                Purpose purpose = actualPurposes.ElementAt(i);
                if (!PrivacyCheck(o.GetType(), o, purpose))
                {
                    throw new PrivacyException("The owner does not give consent to perform action on " 
                        + o.GetType().Name + " [PersonalData] for " + purpose.name + " [purpose].");
                }
            }
        }

        private static bool PrivacyCheck(Type dataType, Object self, Purpose purpose)
        {
            int? dataId = getPersonalDataId(self);
            if (dataId.HasValue)
            {
                List<Ownership> ownerships = Context.context.Ownership.Where(o => o.dataId == dataId).ToList();
                for (int j = 0; j < ownerships.Count; j++)
                {
                    if (consented(ownerships.ElementAt(j), purpose))
                    {
                        return true;
                    }
                }
            }
            return false;
        }

        private static int? getPersonalDataId(Object o)
        {
            if (o != null)
            {
                {%- for pd in pm.personalData %}
                if (o.GetType() == typeof({{ pd }}))
                {
                    return (o as {{ pd }}).dataId;
                }
                {%- endfor %}
            }
            throw new Exception("Current accessed object is not a personal data object!");
        }

        private static bool consented(Ownership ownership, Purpose actualpurpose)
        {
            return Context.context.Consent.Any(c => c.ownership == ownership && c.purpose == actualpurpose);
        }

        // Authorization checks
        public static bool PurposeBasedCheckCreateObject(string entity)
        {
            for (int i = 0; i < actualPurposes.Count; i++)
            {
                Purpose purpose = actualPurposes.ElementAt(i);
                {{ sm.userClass }} caller = Context.GetCurrentUser();
                if (!PurposeBasedCheckCreateObject(entity, caller, purpose))
                {
                    throw new PrivacyException("The owner does not give consent to create object of type " 
                        + entity + " for " + purpose.name + " purpose.");
                }
            }
            return true;
        }

        private static bool PurposeBasedCheckCreateObject(string entity, {{ sm.userClass }} caller, Purpose purpose)
        {
            {%- for p in pm.policy %}
            {%- if p.action == "create" and "class" in p.resource %}
            if (entity == "{{p.resource.class}}") 
            {
                //TODO: Implement OCL constraint: {{ p.constraint.ocl }}
                return true;
            }
            {%- endif %}
            {%- endfor %}
            return false;
        }

        public static bool PurposeBasedCheckReadAttribute(string entity, string attribute, object self)
        {
            for (int i = 0; i < actualPurposes.Count; i++)
            {
                Purpose purpose = actualPurposes.ElementAt(i);
                {{ sm.userClass }} caller = Context.GetCurrentUser();
                if (!PurposeBasedCheckReadAttribute(entity, attribute, self, caller, purpose))
                {
                    throw new PrivacyException("The owner does not give consent to read value of " 
                        + attribute + " of " + entity + " for " + purpose.name + " purpose.");
                }
            }
            return true;
        }

        private static bool PurposeBasedCheckReadAttribute(string entity, string attribute, object self, object caller, Purpose purpose)
        {
            {%- for p in pm.policy %}
            {%- if p.action == "read" and "class" in p.resource and "attribute" in p.resource %}
            if (entity == "{{p.resource.class}}" && attribute == "{{p.resource.attribute}}") 
            {
                //TODO: Implement OCL constraint: {{ p.constraint.ocl }}
                return true;
            }
            {%- endif %}
            {%- endfor %}
            return false;
        }

        public static bool PurposeBasedCheckUpdateAttribute(string entity, string attribute, object self, object value)
        {
            for (int i = 0; i < actualPurposes.Count; i++)
            {
                Purpose purpose = actualPurposes.ElementAt(i);
                {{ sm.userClass }} caller = Context.GetCurrentUser();
                if (!PurposeBasedCheckUpdateAttribute(entity, attribute, self, value, caller, purpose))
                {
                    throw new PrivacyException("The owner does not give consent to update value of " 
                        + attribute + " of " + entity + " for " + purpose.name + " purpose.");
                }
            }
            return true;
        }

        private static bool PurposeBasedCheckUpdateAttribute(string entity, string attribute, object self, object value, object caller, Purpose purpose)
        {
            {%- for p in pm.policy %}
            {%- if p.action == "update" and "class" in p.resource and "attribute" in p.resource %}
            if (entity == "{{p.resource.class}}" && attribute == "{{p.resource.attribute}}") 
            {
                //TODO: Implement OCL constraint: {{ p.constraint.ocl }}
                return true;
            }
            {%- endif %}
            {%- endfor %}
            return false;
        }
          
        public static bool PurposeBasedCheckDeleteObject(string entity, object self)
        {
            for (int i = 0; i < actualPurposes.Count; i++)
            {
                Purpose purpose = actualPurposes.ElementAt(i);
                {{ sm.userClass }} caller = Context.GetCurrentUser();
                if (!PurposeBasedCheckDeleteObject(entity, self, caller, purpose))
                {
                    throw new PrivacyException("The owner does not give consent to delete object of type " 
                        + entity + " for " + purpose.name + " purpose.");
                }
            }
            return true;
        }

        private static bool PurposeBasedCheckDeleteObject(string entity, object self, object caller, Purpose purpose)
        {
            {%- for p in pm.policy %}
            {%- if p.action == "delete" and "class" in p.resource %}
            if (entity == "{{p.resource.class}}") 
            {
                //TODO: Implement OCL constraint: {{ p.constraint.ocl }}
                return true;
            }
            {%- endif %}
            {%- endfor %}
            return false;
        }

        public static bool PurposeBasedCheckCreateLink(string association, object left, object right)
        {
            for (int i = 0; i < actualPurposes.Count; i++)
            {
                Purpose purpose = actualPurposes.ElementAt(i);
                {{ sm.userClass }} caller = Context.GetCurrentUser();
                if (!PurposeBasedCheckCreateLink(association, left, right, caller, purpose))
                {
                    throw new PrivacyException("The owner does not give consent to create object of type " 
                        + association + " for " + purpose.name + " purpose.");
                }
            }
            return true;
        }

        private static bool PurposeBasedCheckCreateLink(string association, object left, object right, object caller, Purpose purpose)
        {
            {%- for p in pm.policy %}
            {%- if p.action == "create" and "association" in p.resource %}
            if (association == "{{p.resource.association}}") 
            {
                //TODO: Implement OCL constraint: {{ p.constraint.ocl }}
                return true;
            }
            {%- endif %}
            {%- endfor %}
            return false;
        }

        public static bool PurposeBasedCheckRemoveLink(string association, object self)
        {
            for (int i = 0; i < actualPurposes.Count; i++)
            {
                Purpose purpose = actualPurposes.ElementAt(i);
                {{ sm.userClass }} caller = Context.GetCurrentUser();
                if (!PurposeBasedCheckRemoveLink(association, self, caller, purpose))
                {
                    throw new PrivacyException("The owner does not give consent to remove object of type " 
                        + association + " for " + purpose.name + " purpose.");
                }
            }
            return true;
        }

        private static bool PurposeBasedCheckRemoveLink(string association, object self, object caller, Purpose purpose)
        {
            {%- for p in pm.policy %}
            {%- if p.action == "delete" and "association" in p.resource %}
            if (association == "{{p.resource.association}}") 
            {
                //TODO: Implement OCL constraint: {{ p.constraint.ocl }}
                return true;
            }
            {%- endif %}
            {%- endfor %}
            return false;
        }

        public static bool PurposeBasedCheckReadLink(string association, object self)
        {
            for (int i = 0; i < actualPurposes.Count; i++)
            {
                Purpose purpose = actualPurposes.ElementAt(i);
                {{ sm.userClass }} caller = Context.GetCurrentUser();
                if (!PurposeBasedCheckReadLink(association, self, caller, purpose))
                {
                    throw new PrivacyException("The owner does not give consent to read object of type " 
                        + association + " for " + purpose.name + " purpose.");
                }
            }
            return true;
        }

        private static bool PurposeBasedCheckReadLink(string association, object self, object caller, Purpose purpose)
        {
            {%- for p in pm.policy %}
            {%- if p.action == "read" and "association" in p.resource %}
            if (association == "{{p.resource.association}}") 
            {
                //TODO: Implement OCL constraint: {{ p.constraint.ocl }}
                return true;
            }
            {%- endif %}
            {%- endfor %}
            return false;
        }

        public static bool PurposeBasedCheckExecuteMethod(string entity, string methodName, object self)
        {
            for (int i = 0; i < actualPurposes.Count; i++)
            {
                Purpose purpose = actualPurposes.ElementAt(i);
                {{ sm.userClass }} caller = Context.GetCurrentUser();
                if (!PurposeBasedCheckExecuteMethod(entity, methodName, self, caller, purpose))
                {
                    throw new PrivacyException("The owner does not give consent to execute method " 
                        + methodName + " of class " + entity + " for " + purpose.name + " purpose.");
                }
            }
            return true;
        }

        private static bool PurposeBasedCheckExecuteMethod(string entity, string methodName, object self, object caller, Purpose purpose)
        {
            {%- for p in pm.policy %}
            {%- if p.action == "execute" and "class" in p.resource and "method" in p.resource %}
            if (entity == "{{p.resource.class}}" && methodName == "{{p.resource.method}}") 
            {
                //TODO: Implement OCL constraint: {{ p.constraint.ocl }}
                return true;
            }
            {%- endif %}
            {%- endfor %}
            return false;
        }
    }
}
