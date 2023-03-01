using {{ projectname }}.Data;
using {{ projectname }}.Models;
using {{ projectname }}.Privacy;
using System.Security.Claims;

namespace {{ projectname }}.Security
{
    public class SecurityEnforcer
    {
        // Authorization checks
        public static void AuthorizationCheckCreateObject(string entity)
        {
            {{ sm.userClass }} caller = Context.GetCurrentUser();
            string role = Context.GetCurrentRole();
            bool res = false;
            {%- for r in sm.roles %}
            if (role == "{{ r.name }}")
            {
                res = AuthorizationCheckCreateObject{{ r.name }}(entity, caller);
            }
            {%- endfor %}
            if (!res) 
            {
                throw new UnauthorizedActionException("No access right for create object of class " + entity);
            }
        }
        {%- for r in sm.roles %}
        private static bool AuthorizationCheckCreateObject{{ r.name }}(string entity, {{ sm.userClass }} caller)
        {
            {%- if "extends" in r %}
            if (AuthorizationCheckCreateObject{{ r.extends }}(entity, caller)) 
            {
                return true;
            }    
            {%- endif %}
            {%- for p in sm.policy %}
            {%- if r.name == p.role and p.action == "create" and "class" in p.resource %}
            if (entity == "{{ p.resource.class }}")
            {
                //TODO: Implement OCL constraint: {{ p.auth }}
                return true;
            }
            {%- endif %}
            {%- endfor %}
            return false;
        }
        {%- endfor %}
            
        public static void AuthorizationCheckReadAttribute(string entity, string attribute, object self)
        {
            {{ sm.userClass }} caller = Context.GetCurrentUser();
            string role = Context.GetCurrentRole();
            bool res = false;
            {%- for r in sm.roles %}
            if (role == "{{ r.name }}")
            {
                res = AuthorizationCheckReadAttribute{{ r.name }}(entity, attribute, self, caller);
            }
            {%- endfor %}
            if (!res)
            {
                throw new UnauthorizedActionException("No access right for read attribute " + attribute + " of class " + entity);
            }
        }
        {%- for r in sm.roles %}
        private static bool AuthorizationCheckReadAttribute{{ r.name }}(string entity, string attribute, object self, {{ sm.userClass }} caller)
        {
            {%- if "extends" in r %}
            if (AuthorizationCheckReadAttribute{{ r.extends }}(entity, attribute, self, caller)) 
            {
                return true;
            }    
            {%- endif %}
            {%- for p in sm.policy %}
            {%- if r.name == p.role and p.action == "read" and "class" in p.resource %}
            if (entity == "{{ p.resource.class }}" && attribute == "{{ p.resource.attribute }}")
            {
                //TODO: Implement OCL constraint: {{ p.auth }}
                return true;
            }
            {%- endif %}
            {%- endfor %}
            return false;
        }
        {%- endfor %}

        public static void AuthorizationCheckUpdateAttribute(string entity, string attribute, object self, object value)
        {
            {{ sm.userClass }} caller = Context.GetCurrentUser();
            string role = Context.GetCurrentRole();
            bool res = false;
            {%- for r in sm.roles %}
            if (role == "{{ r.name }}")
            {
                res = AuthorizationCheckUpdateAttribute{{ r.name }}(entity, attribute, self ,value, caller);
            }
            {%- endfor %}
            if (!res)
            {
                throw new UnauthorizedActionException("No access right for update attribute " + attribute + " of class " + entity + " with value " + value.ToString());
            }
        }
        {%- for r in sm.roles %}
        private static bool AuthorizationCheckUpdateAttribute{{ r.name }}(string entity, string attribute, object value, object self, {{ sm.userClass }} caller)
        {
            {%- if "extends" in r %}
            if (AuthorizationCheckUpdateAttribute{{ r.extends }}(entity, attribute, value, self, caller)) 
            {
                return true;
            }    
            {%- endif %}
            {%- for p in sm.policy %}
            {%- if r.name == p.role and p.action == "update" %}
            if (entity == "{{ p.resource.class }}" && attribute == "{{ p.resource.attribute }}")
            {
                //TODO: Implement OCL constraint: {{ p.auth }}
                return true;
            }
            {%- endif %}
            {%- endfor %}
            return false;
        }
        {%- endfor %}
    
        public static void AuthorizationCheckDeleteObject(string entity, object self)
        {
            {{ sm.userClass }} caller = Context.GetCurrentUser();
            string role = Context.GetCurrentRole();
            bool res = false;
            {%- for r in sm.roles %}
            if (role == "{{ r.name }}")
            {
                res = AuthorizationCheckDeleteObject{{ r.name }}(entity, self, caller);
            }
            {%- endfor %}
            if (!res)
            {
                throw new UnauthorizedActionException("No access right for delete object of class " + entity);
            }
        }
        {%- for r in sm.roles %}
        private static bool AuthorizationCheckDeleteObject{{ r.name }}(string entity, object self, {{ sm.userClass }} caller)
        {
            {%- if "extends" in r %}
            if (AuthorizationCheckDeleteObject{{ r.extends }}(entity, self, caller)) 
            {
                return true;
            }    
            {%- endif %}
            {%- for p in sm.policy %}
            {%- if r.name == p.role and p.action == "delete" and "class" in p.resource %}
            if (entity == "{{ p.resource.class }}")
            {
                //TODO: Implement OCL constraint: {{ p.auth }}
                return true;
            }
            {%- endif %}
            {%- endfor %}
            return false;
        }
        {%- endfor %}
        
        public static void AuthorizationCheckCreateLink(string association, object left, object right)
        {
            {{ sm.userClass }} caller = Context.GetCurrentUser();
            string role = Context.GetCurrentRole();
            bool res = false;
            {%- for r in sm.roles %}
            if (role == "{{ r.name }}")
            {
                res = AuthorizationCheckCreateLink{{ r.name }}(association, left, right, caller);
            }
            {%- endfor %}
            if (!res)
            {
                throw new UnauthorizedActionException("No access right for create link of association " + association);
            }
        }
        {%- for r in sm.roles %}
        private static bool AuthorizationCheckCreateLink{{ r.name }}(string association, object left, object right, {{ sm.userClass }} caller)
        {
            {%- if "extends" in r %}
            if (AuthorizationCheckCreateLink{{ r.extends }}(association, left, right, caller)) 
            {
                return true;
            }    
            {%- endif %}
            {%- for p in sm.policy %}
            {%- if r.name == p.role and p.action == "create" and "association" in p.resource %}
            if (association == "{{ p.resource.association }}")
            {
                //TODO: Implement OCL constraint: {{ p.auth }}
                return true;
            }
            {%- endif %}
            {%- endfor %}
            return false;
        }
        {%- endfor %}

        public static void AuthorizationCheckRemoveLink(string association, object self)
        {
            {{ sm.userClass }} caller = Context.GetCurrentUser();
            string role = Context.GetCurrentRole();
            bool res = false;
            {%- for r in sm.roles %}
            if (role == "{{ r.name }}")
            {
                res = AuthorizationCheckRemoveLink{{ r.name }}(association, self, caller);
            }
            {%- endfor %}
            if (!res)
            {
                throw new UnauthorizedActionException("No access right for remove link of association " + association);
            }
        }
        {%- for r in sm.roles %}
        private static bool AuthorizationCheckRemoveLink{{ r.name }}(string association, object self, {{ sm.userClass }} caller)
        {
            {%- if "extends" in r %}
            if (AuthorizationCheckRemoveLink{{ r.extends }}(association, self, caller)) 
            {
                return true;
            }    
            {%- endif %}
            {%- for p in sm.policy %}
            {%- if r.name == p.role and p.action == "delete" and "association" in p.resource %}
            if (association == "{{ p.resource.association }}")
            {
                //TODO: Implement OCL constraint: {{ p.auth }}
                return true;
            }
            {%- endif %}
            {%- endfor %}
            return false;
        }
        {%- endfor %}

        public static void AuthorizationCheckReadLink(string association, object self)
        {
            {{ sm.userClass }} caller = Context.GetCurrentUser();
            string role = Context.GetCurrentRole();
            bool res = false;
            {%- for r in sm.roles %}
            if (role == "{{ r.name }}")
            {
                res = AuthorizationCheckReadLink{{ r.name }}(association, self, caller);
            }
            {%- endfor %}
            if (!res)
            {
                throw new UnauthorizedActionException("No access right for read link of association " + association);
            }
        }
        {%- for r in sm.roles %}
        private static bool AuthorizationCheckReadLink{{ r.name }}(string association, object self, {{ sm.userClass }} caller)
        {
            {%- if "extends" in r %}
            if (AuthorizationCheckReadLink{{ r.extends }}(association, self, caller)) 
            {
                return true;
            }    
            {%- endif %}
            {%- for p in sm.policy %}
            {%- if r.name == p.role and p.action == "read" and "association" in p.resource %}
            if (association == "{{ p.resource.association }}")
            {
                //TODO: Implement OCL constraint: {{ p.auth }}
                return true;
            }
            {%- endif %}
            {%- endfor %}
            return false;
        }
        {%- endfor %}

        public static void AuthorizationCheckExecuteMethod(string entity, string methodName, object self)
        {
            {{ sm.userClass }} caller = Context.GetCurrentUser();
            string role = Context.GetCurrentRole();
            bool res = false;
            {%- for r in sm.roles %}
            if (role == "{{ r.name }}")
            {
                res = AuthorizationCheckExecuteMethod{{ r.name }}(entity, methodName, self, caller);
            }
            {%- endfor %}
            if (!res)
            {
                throw new UnauthorizedActionException("No access right for execute method " + methodName + " of " + entity);
            }
        }
        {%- for r in sm.roles %}
        private static bool AuthorizationCheckExecuteMethod{{ r.name }}(string entity, string methodName, object self, {{ sm.userClass }} caller)
        {
            {%- if "extends" in r %}
            if (AuthorizationCheckExecuteMethod{{ r.extends }}(entity, methodName, self, caller)) 
            {
                return true;
            }    
            {%- endif %}
            {%- for p in sm.policy %}
            {%- if r.name == p.role and p.action == "execute" and "association" in p.resource %}
            if (entity == "{{ p.resource.association }}" && methodName == "{{ p.resource.method }}")
            {
                //TODO: Implement OCL constraint: {{ p.auth }}
                return true;
            }
            {%- elif r.name == p.role and p.action == "execute" and "class" in p.resource %}
            if (entity == "{{ p.resource.class }}" && methodName == "{{ p.resource.method }}")
            {
                //TODO: Implement OCL constraint: {{ p.auth }}
                return true;
            }
            {%- endif %}
            {%- endfor %}
            return false;
        }
        {%- endfor %}
    }
}
