namespace ConfMS.Models 
{
    public class PublishPaperViewModel
    {
        public string Title { get; set; }
        public int Year { get; set; }
        public List<Researcher> AllResearchers { get; set; } = new List<Researcher>(); // coauthors (researchers)
        public List<int> CoauthorIds { get; set; } = new List<int>(); // Initialize with selected coauthors if needed
        public List<Researcher> SelectedCoauthors { get; set; } = new List<Researcher>(); // Initialize with selected coauthors if needed
    }
}
