using {{projectname}}.Data;

namespace {{projectname}}.Models
{
    public class Policy
    {
        public Purpose purpose { get; set; }
        public List<string> personalData { get; set; }
        public List<Ownership> ownerships { get; set; }
        public string desc { get; set; }

        public bool decision { get; set; }
        public bool disabled { get; set; }

        public string data { get; set; }

        public Policy() {}

        public void addDecision(string userId)
        {
            decision = true;
            personalData.ForEach(p =>
            {
                ownerships = Context.context.Ownership.Where(o => o.userId == userId && o.data.data == p).ToList();
                if (ownerships.Count == 0)
                {
                    disabled = true;
                    return;
                }
                ownerships.ForEach(o =>
                {
                    if (!Context.context.Consent.Select(c => c.ownership).Contains(o))
                    {
                        decision = false;
                        return;
                    }
                });
            });
        }

        public void setData()
        {
            data = string.Empty;
            for (int i = 0; i < personalData.Count; i++)
            {
                data += personalData[i];
                if (i != personalData.Count - 1)
                {
                    data += ", ";
                }
            }
        }

        public void accept()
        {
            ownerships.ForEach(o =>
            {
                Consent c = new Consent();
                c.ownership = o;
                c.purpose = purpose;
                Context.context.Consent.Add(c);
            });
            Context.context.SaveChanges();
        }

        public void reject()
        {
            List<Consent> consents = Context.context.Consent.Where(c => ownerships.Contains(c.ownership)).ToList();
            consents.ForEach(c =>
            {
                Context.context.Consent.Remove(c);
            });
            Context.context.SaveChanges();
        }
    }
}
