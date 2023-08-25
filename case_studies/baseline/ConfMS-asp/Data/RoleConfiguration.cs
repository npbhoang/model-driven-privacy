// (c) 2023 Anonymous Author(s)
// Generated code

using ConfMS.Models;
using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Metadata.Builders;

namespace ConfMS.Data
{
	public class RoleConfiguration : IEntityTypeConfiguration<Role>
	{
		private const string VISITORROLE = "2301D884-221A-4E7D-B509-0113DCC043E1";
		private Guid ChairROLE = Guid.NewGuid();
		private Guid PCROLE = Guid.NewGuid();
		private Guid NormalROLE = Guid.NewGuid();
		public void Configure(EntityTypeBuilder<Role> builder)
		{
			Role Chair = new Role { Id = ChairROLE, Name = "Chair", NormalizedName = "Chair".ToUpper()};
			Role PC = new Role { Id = PCROLE, Name = "PC", NormalizedName = "PC".ToUpper()};
			Role Normal = new Role { Id = NormalROLE, Name = "Normal", NormalizedName = "Normal".ToUpper()};
			PC.ParentId = ChairROLE;
			Normal.ParentId = PCROLE;
			builder.HasData(
                new Role { Id = new Guid(VISITORROLE), Name = "Visitor", NormalizedName = "Visitor".ToUpper() },
                Chair,
                PC,
                Normal
			);
		}
	}
}