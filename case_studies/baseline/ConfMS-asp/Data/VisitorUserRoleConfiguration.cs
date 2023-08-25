// (c) 2023 Anonymous Author(s)
// Generated code

using Microsoft.AspNetCore.Identity;
using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Metadata.Builders;

namespace ConfMS.Data
{
	public class VisitorUserRoleConfiguration : IEntityTypeConfiguration<IdentityUserRole<Guid>>
	{
        private const string VISITORUSER = "B22698B8-42A2-4115-9631-1C2D1E2AC5F7";
        private const string VISITORROLE = "2301D884-221A-4E7D-B509-0113DCC043E1";
		public void Configure(EntityTypeBuilder<IdentityUserRole<Guid>> builder)
        {
            IdentityUserRole<Guid> iur = new IdentityUserRole<Guid>
            {
                RoleId = new Guid(VISITORROLE),
                UserId = new Guid(VISITORUSER)
            };

            builder.HasData(iur);
        }
	}
}