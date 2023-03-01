// Copyright (c) 2023 All Rights Reserved
// Generated code

using {{projectname}}.Data;
using {{projectname}}.Privacy;
using {{projectname}}.Security;
using System.ComponentModel.DataAnnotations;
using System.ComponentModel.DataAnnotations.Schema;

namespace {{projectname}}.Models
{
    {%- if "isAssociation" in c and c.isAssociation %}
    [AssociationClass]
    {%- else %}
    [Class]
    {%- endif %}
    public class {{c.class}}
    {
        [Key]
        public int Id { get; set; }

        {%- if c.class == sm.userClass %}
        [ForeignKey("ApplicationUser")]
        public string? userId { get; set; }
        public virtual ApplicationUser? user { get; set; }
        public string role { get; set; }
        {%- endif %}
        {%- if isPersonalData(c,pm) %}
        [ForeignKey("PersonalData")]
        public int? dataId { get; set; }
        public virtual PersonalData? data { get; set; }
        {%- endif %}
        {%- if "attributes" in c %}
        {% for att in c.attributes %}
        [SecuredData]
        public {{type(att.type)}}? {{att.name}} { get; set; }
        {% endfor %}
        {%- endif %}
        {% if "isAssociation" in c and c.isAssociation %}
        {% for end in c.ends %}
        [ForeignKey("{{end.target}}")]
        [SecuredData]
        public int? {{type(end.name)}}Id { get; set; }
        [SecuredData]
        public virtual {{type(end.target)}}? {{type(end.name)}} { get; set; }
        {% endfor %}
        {%- endif %}
        {%- if "methods" in c %}
        {% for met in c.methods %}
        [SecuredMethod{{label(c,met.name,pm)}}]
        public void {{met.name}} ()
        {
            // TODO: Implement method stubs
            return;
        }
        {% endfor %}
        {%- endif %}
        {%- if "isAssociation" in c and c.isAssociation %}
        public {{c.class}} () {}

        [SecuredMethod]
        public static {{c.class}} create ({{ c.ends[0].target }} left, {{ c.ends[1].target }} right) 
        {
            {{ c.class }} obj = new {{ c.class }}();
            obj.{{ c.ends[0].name }} = left;
            obj.{{ c.ends[1].name }} = right;
            return obj;
        }
        {%- else %}
        public {{c.class}} () {}

        [SecuredMethod]
        public static {{ c.class }} create () {
            return new {{ c.class }} ();
        }
        {%- endif %}

        [SecuredMethod]
        public static void delete ({{ c.class }} obj) {
            Context.context.{{ c.class }}.Remove(obj);
        }

    }
}
