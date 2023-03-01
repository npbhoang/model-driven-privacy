using Microsoft.AspNetCore.Identity;
using System.ComponentModel.DataAnnotations;
using System.ComponentModel.DataAnnotations.Schema;

namespace {{projectname}}.Models
{
    public class Ownership
    {
        [Key]
        public int id { get; set; }
        [ForeignKey("ApplicationUser")]
        public string? userId { get; set; }
        public virtual IdentityUser? user { get; set; }

        [ForeignKey("PersonalData")]
        public int? dataId { get; set; }
        public virtual PersonalData? data { get; set; }
    }
}
