using {{projectname}}.Models;
using {{projectname}}.Privacy;
using System.Security.Claims;

namespace {{projectname}}.Data
{
    public class Context
    {
        public static ApplicationDbContext context;

        public static {{ sm.userClass }} GetCurrentUser()
        {
            var httpContext = new HttpContextAccessor().HttpContext;
            var currentUser = httpContext.User.Claims.Where(c => c.Type == ClaimTypes.NameIdentifier).ToList();
            if (currentUser.Count == 0)
            {
                return null;
            }
            else
            {
                {{ sm.userClass }} caller = context.{{ sm.userClass }}.Where(u => u.userId == currentUser.ElementAt(0).Value).First();
                return caller;
            }
        }

        public static string GetCurrentRole()
        {
            {{ sm.userClass }} caller = GetCurrentUser();
            if (caller == null)
            {
                return "VISITOR";
            }
            return caller.role;
        }

        public static Purpose getPurpose(string purpose)
        {
            List<Purpose> purposes = context.Purpose.Where(p => p.name == purpose).ToList();
            if (purposes.Count > 0)
            {
                return purposes[0];
            }
            throw new Exception("There is no purpose declared!");
        }

        public static List<Policy> getPolicy()
        {
            List<Policy> policies = new List<Policy>();
            {%- for p in pm.policy %}
            {% set outer_loop = loop %}
            Policy p{{ outer_loop.index }} = new Policy();
            p{{ outer_loop.index }}.purpose = getPurpose("{{p.purpose}}");
            p{{ outer_loop.index }}.desc = "{{p.constraint.desc}}";
            List<string> personalData{{ outer_loop.index }} = new List<string>();
            {%- for r in p.resources %}
            personalData{{ outer_loop.index }}.Add("{{r.class}}");
            {%- endfor %}
            p{{ outer_loop.index }}.personalData = personalData{{ outer_loop.index }};
            policies.Add(p{{ outer_loop.index }});
            {%- endfor %}
            return policies;
        }
    }
}
