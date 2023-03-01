using {{ projectname }}.Models;
using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Metadata.Builders;

namespace {{ projectname }}.Data
{
	public class PurposeConfiguration : IEntityTypeConfiguration<Purpose>
	{
		public void Configure(EntityTypeBuilder<Purpose> builder)
		{
            builder.ToTable("Purpose");
			builder.HasData
            (
                {% for p in pm.purposes %}
                new Purpose({{ loop.index }}, "{{ p.name }}"){% if not loop.last %},{% endif %}
                {% endfor %}
            );
		}
	}
}