using Microsoft.AspNetCore.Mvc.Filters;
using PostSharp.Aspects;
using PostSharp.Serialization;
using {{projectname}}.Privacy;

namespace {{projectname}}.Security
{
    [PSerializable]
    public class SecuredDataAttribute : LocationInterceptionAspect
    {
        public string? purpose { get; set; }

        // Code generated for authorization constraints
        public override void OnGetValue(LocationInterceptionArgs args)
        {
            object self = args.Instance;
            string entityName = args.Binding.LocationInfo.Name;
            ClassAttribute? classAttribute = (ClassAttribute?) System.Attribute.GetCustomAttribute(self.GetType(), typeof(ClassAttribute));
            if (classAttribute != null)
            {
                string attributeName = args.Binding.LocationInfo.DeclaringType.Name;
                SecurityEnforcer.AuthorizationCheckReadAttribute(entityName, attributeName, self);
                PrivacyEnforcer.PrivacyCheck(self);
                PrivacyEnforcer.PurposeBasedCheckReadAttribute(entityName, attributeName, self);
            }
            else 
            { 
                SecurityEnforcer.AuthorizationCheckReadLink(entityName, self);
                PrivacyEnforcer.PrivacyCheck(self);
                PrivacyEnforcer.PurposeBasedCheckReadLink(entityName, self);
            }
            base.OnGetValue(args);
        }

        // Code generated for authorization constraints
        public override void OnSetValue(LocationInterceptionArgs args)
        {
            object value = args.Value;
            object self = args.Instance;
            ClassAttribute? classAttribute = (ClassAttribute?) System.Attribute.GetCustomAttribute(self.GetType(), typeof(ClassAttribute));
            if (classAttribute != null)
            {
                string entityName = args.Binding.LocationInfo.Name;
                string attributeName = args.Binding.LocationInfo.DeclaringType.Name;
                SecurityEnforcer.AuthorizationCheckUpdateAttribute(entityName, attributeName, self, value);
                PrivacyEnforcer.PrivacyCheck(self);
                PrivacyEnforcer.PurposeBasedCheckUpdateAttribute(entityName, attributeName, self, value);
            }
            base.OnSetValue(args);
        }
    }
}
