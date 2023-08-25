// (c) 2023 Anonymous Author(s)
// Generated code

using ConfMS.Models;
using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Metadata.Builders;

namespace ConfMS.Data
{
	public class PurposeConfiguration : IEntityTypeConfiguration<Purpose>
	{
		
		public void Configure(EntityTypeBuilder<Purpose> builder)
		{
			Purpose PublishPaper = new Purpose { Id = 1, purpose = "PublishPaper" };
			Purpose AssignReviewer = new Purpose { Id = 2, purpose = "AssignReviewer" };
			Purpose RecommendPapers = new Purpose { Id = 3, purpose = "RecommendPapers" };
			Purpose Any = new Purpose { Id = 4, purpose = "Any" };
			PublishPaper.ParentId = Any.Id;PublishPaper.ParentId = Any.Id;AssignReviewer.ParentId = Any.Id;AssignReviewer.ParentId = Any.Id;RecommendPapers.ParentId = Any.Id;RecommendPapers.ParentId = Any.Id;
			builder.HasData
            (
				PublishPaper,
				AssignReviewer,
				RecommendPapers,
				Any
            );
		}
	}
}