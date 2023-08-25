// (c) 2023 Anonymous Author(s)
// Generated code

using ConfMS.Models;
using Microsoft.AspNetCore.Identity;
using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Metadata.Builders;

namespace ConfMS.Data
{
	public class VisitorUserConfiguration : IEntityTypeConfiguration<User>
	{
        private const string VISITORUSER = "B22698B8-42A2-4115-9631-1C2D1E2AC5F7";
		public void Configure(EntityTypeBuilder<User> builder)
		{
			var visitor = new User
            {
                Id = new Guid(VISITORUSER),
                UserName = "Visitor",
                NormalizedUserName = "Visitor".ToUpper()
            };

            visitor.PasswordHash = PassGenerate(visitor);

            builder.HasData(visitor);
		}

		public string PassGenerate(User user)
        {
            var passHash = new PasswordHasher<User>();
            return passHash.HashPassword(user, "secret");
        }
	}
}