using Microsoft.AspNetCore.Mvc.Filters;
using PostSharp.Aspects;
using PostSharp.Serialization;

namespace {{projectname}}.Privacy
{
    [PSerializable]
    public class PersonalDataAttribute : LocationInterceptionAspect
    {
        // Code generated for checking privacy
        public override void OnGetValue(LocationInterceptionArgs args)
        {
            PrivacyEnforcer.PrivacyCheck(args.Instance);
            base.OnGetValue(args);
        }
        // Code generated for checking privacy
        public override void OnSetValue(LocationInterceptionArgs args)
        {
            PrivacyEnforcer.PrivacyCheck(args.Instance);
            base.OnSetValue(args);
        }
    }
}
