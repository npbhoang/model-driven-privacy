// (c) 2023 Anonymous Author(s)
// Generated code

using ConfMS.Models;
using System.Security.Claims;

namespace ConfMS.Data
{
    public class Context
    {
        public static ApplicationDbContext? context;
        private const string VISITORUSER = "B22698B8-42A2-4115-9631-1C2D1E2AC5F7";
        public static User GetCurrentUser()
        {
            var httpContext = new HttpContextAccessor().HttpContext;
            var users = httpContext?.User.Claims.Where(c => c.Type == ClaimTypes.NameIdentifier).ToList();
            if (users == null || users.Count == 0)
            {
                return GetVisitorUser();
            }
            else
            {
                var currentUserId = users.ElementAt(0).Value;
                Guid guid = new Guid(currentUserId);
                return context.User.Where(u => u.Id == guid).First();
            }
        }

        public static User GetVisitorUser()
        {
            Guid user = new Guid(VISITORUSER);
            return context.User.Where(u => u.Id == user).First();
        }

        public static Role? GetRole(User caller)
        {
            var roleIds = context.UserRoles.Where(ur => ur.UserId == caller.Id).Select(ur => ur.RoleId).ToList();
            if (roleIds == null || roleIds.Count == 0)
            {
                return null;
            }
            else
            {
                var roleId = roleIds.ElementAt(0);
                return context.Roles.Where(r => r.Id == roleId).First();
            }
        }

        public static Purpose getPurpose(string purpose)
        {
            List<Purpose> purposes = context.Purpose.ToList();
            List<Purpose> myPurposes = purposes.Where(p => p.purpose == purpose).ToList();
            if (myPurposes.Count > 0)
            {
                return myPurposes[0];
            }
            throw new Exception("There is no purpose declared with name " + purpose + "!");
        }

        public static PersonalData getPersonalData(string personalDatum)
        {
            List<PersonalData> personalData = context.PersonalData.ToList();
            List<PersonalData> myPersonalData = personalData.Where(pd => pd.name == personalDatum).ToList();
            if (myPersonalData.Count > 0)
            {
                return myPersonalData[0];
            }
            throw new Exception("There is no personal data declared with name " + personalDatum + "!");
        }

        public static List<Policy> getPolicy()
        {
            List<Policy> policies = new List<Policy>();
            
            Policy policy1 = new Policy();
            policy1.Id = 1;
            policy1.purpose = getPurpose("AssignReviewer");
            policy1.desc = "true";
            SortedSet<string> personalDataTypes1 = new SortedSet<string>
            {
                "Researcher",
                "Researcher",
                "Researcher",
                "Researcher"
            };
            policy1.personalDataTypes = personalDataTypes1;
            policies.Add(policy1);
            
            Policy policy2 = new Policy();
            policy2.Id = 2;
            policy2.purpose = getPurpose("PublishPaper");
            policy2.desc = "true";
            SortedSet<string> personalDataTypes2 = new SortedSet<string>
            {
                "Researcher"
            };
            policy2.personalDataTypes = personalDataTypes2;
            policies.Add(policy2);
            
            Policy policy3 = new Policy();
            policy3.Id = 3;
            policy3.purpose = getPurpose("RecommendPapers");
            policy3.desc = "you are a student";
            SortedSet<string> personalDataTypes3 = new SortedSet<string>
            {
                "Researcher",
                "Researcher"
            };
            policy3.personalDataTypes = personalDataTypes3;
            policies.Add(policy3);
            return policies;
        }

        public static void accept(User currentUser, Policy policy)
        {
            SortedSet<string> personalDataTypes = policy.personalDataTypes;
            foreach (string pdt in personalDataTypes)
            {
                addConsent(currentUser, pdt, policy.purpose);
            }
            context.SaveChanges();
        }

        private static void addConsent(User currentUser, string data, Purpose purpose)
        {
            context.Consent.Add(new Consent { user = currentUser, data = data, purpose = purpose });
            List<Purpose> childPurposes = context.Purpose.Where(p => p.Parent == purpose).ToList();
            foreach (Purpose p in childPurposes)
            {
                addConsent(currentUser, data, p);
            }
        }

        public static void revoke(User currentUser, Policy policy)
        {
            SortedSet<string> personalDataTypes = policy.personalDataTypes;
            foreach (string pdt in personalDataTypes)
            {
                revokeConsent(currentUser, pdt, policy.purpose);
            }
            context.SaveChanges();
        }

        private static void revokeConsent(User currentUser, string data, Purpose purpose)
        {
            List<Consent> myConsents = context.Consent.Where(c => c.user == currentUser
                                                                  && c.purpose == purpose
                                                                  && c.data == data).ToList();
            foreach (Consent consent in myConsents)
            {
                context.Consent.Remove(consent);
            }
            if (purpose.Parent != null)
            {
                revokeConsent(currentUser, data, purpose.Parent);
            }
        }
    }
}