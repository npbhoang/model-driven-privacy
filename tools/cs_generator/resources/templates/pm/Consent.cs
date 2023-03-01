using System.ComponentModel.DataAnnotations;
using System.ComponentModel.DataAnnotations.Schema;

namespace {{projectname}}.Models
{
    public class Consent
    {
        [Key]
        public int id { get; set; }
        [ForeignKey("Purpose")]
        public int purposeId { get; set; }
        public virtual Purpose purpose { get; set; }

        [ForeignKey("Ownership")]
        public int ownershipId { get; set; }
        public virtual Ownership ownership { get; set; }

        public Consent()
        {
            
        }
    }
}
