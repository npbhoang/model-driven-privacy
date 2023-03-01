using System.ComponentModel.DataAnnotations;
using System.ComponentModel.DataAnnotations.Schema;

namespace {{projectname}}.Models
{
    public class PersonalData
    {
        [Key]
        public int Id { get; set; }
        public string? data { get; set; }
        public PersonalData()
        {

        }
    }
}
