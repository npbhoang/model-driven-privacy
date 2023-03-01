using System.ComponentModel.DataAnnotations;
using System.ComponentModel.DataAnnotations.Schema;

namespace {{projectname}}.Models
{
    public class Purpose
    {
        public Purpose(int id, string name)
        {
            this.id = id;
            this.name = name;
        }

        [Key]
        public int id { get; set; }
        public string? name { get; set; }

    }
}
