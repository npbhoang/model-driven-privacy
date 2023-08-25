using ConfMS.Data;
using ConfMS.Models;
using Microsoft.AspNetCore.Mvc;

public class ResearcherController : Controller
{
    private readonly ApplicationDbContext _context;

    public ResearcherController(ApplicationDbContext context)
    {
        _context = context;
    }

    public IActionResult RecommendPapers()
    {
        User u = Context.GetCurrentUser();
        List<Researcher> rs = _context.Researcher.ToList();
        Researcher r = _context.Researcher.Where(r => r.user == u).FirstOrDefault();
        List<Paper> recommendedPapers = r == null ? new List<Paper>() : r.recommendPapers();

        var viewModel = new RecommendationPapersViewModel
        {
            RecommendedPapers = recommendedPapers
        };

        return View(viewModel);
    }
}
