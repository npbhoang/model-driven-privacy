using PostSharp.Aspects;
using PostSharp.Serialization;
using {{projectname}}.Models;
using {{projectname}}.Privacy;

namespace {{projectname}}.Security
{
    [PSerializable]
    public class SecuredMethod : OnMethodBoundaryAspect
    {
        public string? purpose { get; set; }

        public override void OnEntry(MethodExecutionArgs args)
        {
            // Code generated for authorization checks
            string methodName = args.Method.Name;
            Type entity = args.Method.DeclaringType;
            ClassAttribute? classAttribute = (ClassAttribute?) System.Attribute.GetCustomAttribute(entity, typeof(ClassAttribute));
            if (classAttribute != null)
            {
                if (methodName == "create")
                {
                    SecurityEnforcer.AuthorizationCheckCreateObject(entity.Name);
                    PrivacyEnforcer.PurposeBasedCheckCreateObject(entity.Name);
                }
                else if (methodName == "delete")
                {
                    object self = args.Arguments.GetArgument(0);
                    SecurityEnforcer.AuthorizationCheckDeleteObject(entity.Name, self);
                    PrivacyEnforcer.PrivacyCheck(self);
                    PrivacyEnforcer.PurposeBasedCheckDeleteObject(entity.Name, self);
                } 
                else
                {
                    object self = args.Instance;
                    SecurityEnforcer.AuthorizationCheckExecuteMethod(entity.Name, methodName, self);
                    PrivacyEnforcer.PrivacyCheck(self);
                    PrivacyEnforcer.PurposeBasedCheckExecuteMethod(entity.Name, methodName, self);
                }
            }
            else
            {
                object self = args.Instance;
                if (methodName == "create")
                {
                    object left = args.Arguments.GetArgument(0);
                    object right = args.Arguments.GetArgument(1);
                    if (left != null && right != null)
                    {
                        SecurityEnforcer.AuthorizationCheckCreateLink(entity.Name, left, right);
                        PrivacyEnforcer.PrivacyCheck(left);
                        PrivacyEnforcer.PrivacyCheck(right);
                        PrivacyEnforcer.PurposeBasedCheckCreateLink(entity.Name, left, right);
                    }
                }
                else if (methodName == "delete")
                {
                    SecurityEnforcer.AuthorizationCheckRemoveLink(entity.Name, self);
                    PrivacyEnforcer.PrivacyCheck(self);
                    PrivacyEnforcer.PurposeBasedCheckRemoveLink(entity.Name, self);
                } 
                else
                {
                    SecurityEnforcer.AuthorizationCheckExecuteMethod(entity.Name, methodName, self);
                    PrivacyEnforcer.PrivacyCheck(self);
                    PrivacyEnforcer.PurposeBasedCheckExecuteMethod(entity.Name, methodName, self);
                }
            }

            // Code generated for collecting declared purposes
            if (purpose != null)
            {
                PrivacyEnforcer.push(purpose);
            }
        }

        public override void OnExit(MethodExecutionArgs args)
        {
            // Code generated for removing declared purposes
            if (purpose != null)
            {
                PrivacyEnforcer.pop();
            }
        }
    }
}
