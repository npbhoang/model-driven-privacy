// (c) 2023 Anonymous Author(s)
// Generated code

using Microsoft.AspNetCore.Identity.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore;
using ConfMS.Privacy;
using ConfMS.Security;
using ConfMS.Models;

namespace ConfMS.Data
{
    public class ApplicationDbContext : IdentityDbContext<User,Role,Guid>
{
        public ApplicationDbContext(DbContextOptions<ApplicationDbContext> options)
            : base(options)
        {
            Context.context = this;
        }
        public DbSet<Paper> Paper { get; set; }
        public DbSet<Researcher> Researcher { get; set; }
        public DbSet<Consent> Consent { get; set; }
        public DbSet<PersonalData> PersonalData { get; set; }
        public DbSet<Purpose> Purpose { get; set; }
        public DbSet<User> User { get; set; }
        public DbSet<Role> Role { get; set; }

        protected override void OnModelCreating(ModelBuilder modelBuilder)
        {
            base.OnModelCreating(modelBuilder);
            modelBuilder.Entity<Researcher>()
            .HasOne(e => e.user);
            modelBuilder.Entity<Researcher>()
            .HasOne(e => e.data);
            modelBuilder.Entity<Researcher>()
            .HasMany(e => e._papers)
            .WithMany(e => e._authors)
            .UsingEntity("Authorship",
                j => j.HasKey("_papersId", "_authorsId")
                );
            modelBuilder.Entity<Researcher>()
            .HasMany(e => e._students)
            .WithMany(e => e._advisers)
            .UsingEntity("Advisorship",
                l => l.HasOne(typeof(Researcher)).WithMany().HasForeignKey("_advisersId").HasPrincipalKey(nameof(ConfMS.Models.Researcher.Id)),
                r => r.HasOne(typeof(Researcher)).WithMany().HasForeignKey("_studentsId").HasPrincipalKey(nameof(ConfMS.Models.Researcher.Id)),
                j => j.HasKey("_studentsId", "_advisersId")
                );
            modelBuilder.Entity<Researcher>()
            .HasMany(e => e._reviews)
            .WithMany(e => e._reviewers)
            .UsingEntity("Reviewship",
                j => j.HasKey("_reviewsId", "_reviewersId")
                );
            modelBuilder.ApplyConfiguration(new RoleConfiguration());
            modelBuilder.ApplyConfiguration(new VisitorUserConfiguration());
            modelBuilder.ApplyConfiguration(new VisitorUserRoleConfiguration());
            modelBuilder.ApplyConfiguration(new PurposeConfiguration());
        }
    }
}