using {{projectname}}.Privacy;
using Microsoft.AspNetCore.Identity.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore;

namespace {{projectname}}.Data
{
    public class ApplicationDbContext : IdentityDbContext
    {
        public ApplicationDbContext(DbContextOptions<ApplicationDbContext> options)
            : base(options)
        {
            Context.context = this;
        }

        {%- for c in dm %}
        public DbSet<{{projectname}}.Models.{{c.class}} > {{c.class}} { get; set; }
        {%- endfor %}
        public DbSet<{{projectname}}.Models.Consent> Consent { get; set; }
        public DbSet<{{ projectname}}.Models.Ownership> Ownership { get; set; }
        public DbSet<{{projectname}}.Models.PersonalData> PersonalData { get; set; }
        public DbSet<{{projectname}}.Models.Purpose> Purpose { get; set; }

        protected override void OnModelCreating(ModelBuilder modelBuilder)
        {
            base.OnModelCreating(modelBuilder);
            modelBuilder.ApplyConfiguration(new PurposeConfiguration());
        }
    }
}