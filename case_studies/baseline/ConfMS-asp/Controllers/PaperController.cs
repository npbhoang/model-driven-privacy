using ConfMS.Data;
using ConfMS.Models;
using Microsoft.AspNetCore.Mvc;
using Microsoft.EntityFrameworkCore;

public class PaperController : Controller
{
    private readonly ApplicationDbContext _context;

    public PaperController(ApplicationDbContext context)
    {
        _context = context;
    }

    public IActionResult AssignReviewers()
    {
        // Step 1: Retrieve candidates
        List<Paper> unpublishedPapers = GetUnpublishedPapers();

        AssignReviewersViewModel viewModel = new AssignReviewersViewModel
        {
            UnpublishedPapers = unpublishedPapers
        };

        return View(viewModel); 
    }

    [HttpGet]
    public IActionResult GetCandidates(int paperId)
    {
        List<Researcher> candidatesWithConflicts = RetrieveCandidatesWithConflicts(paperId);
        List<Researcher> selectingCandidates = RetrieveSelectingCandidates(candidatesWithConflicts);

        var viewModel = new CandidatesViewModel
        {
            candidatesWithConflicts = candidatesWithConflicts,
            selectingCandidates = selectingCandidates
        };

        return PartialView("_CandidatesListPartial", viewModel);
    }

    [HttpPost]
    public IActionResult SelectReviewers(List<int> candidateIds, int paperId)
    {
        Paper? p = _context.Paper.Where(p => p.Id == paperId).SingleOrDefault();
        if (p == null)
        {
            throw new Exception("The selected paper cannot be processed!");
        }
        p.assignReviewer(candidateIds);
        return Json(new { success = true, message = "Reviewers selected successfully." });
    }

    private List<Paper> GetUnpublishedPapers()
    {
        return _context.Paper.ToList();
    }

    private List<Researcher> RetrieveCandidatesWithConflicts(int paperId)
    {
        Paper? p = _context.Paper.Where(p => p.Id == paperId).SingleOrDefault();
        if (p == null) 
        {
            throw new Exception("The selected paper cannot be processed!");
        }
        List<Researcher> authors = p.authors();
        List<Researcher> reviewers = p.reviewers();
        List<Researcher> researchers = _context.Researcher.ToList();
        HashSet<Researcher> conflictResearchers = new HashSet<Researcher>();
        int currentYear = DateTime.Now.Year;
        foreach (Researcher r in researchers)
        {
            List<Paper> recentPapers = r.papers().Where(p => currentYear - p.year <= 2).ToList();
            foreach (Paper recentPaper in recentPapers)
            {
                List<Researcher> recentPaperAuthors = recentPaper.authors();
                recentPaperAuthors.ForEach(r => conflictResearchers.Add(r));
            }
        }
        reviewers.ForEach(r => conflictResearchers.Add(r));
        return _context.Researcher.Where(r => conflictResearchers.Contains(r)).ToList();
    }

    private List<Researcher> RetrieveSelectingCandidates(List<Researcher> candidatesWithConflicts)
    {
        return _context.Researcher.Where(r => !candidatesWithConflicts.Contains(r)).ToList();
    }

    public IActionResult PublishPaper()
    {
        User u = Context.GetCurrentUser();
        List<Researcher> validResearchers = _context.Researcher.Where(r => r.user != u).ToList();

        // Prepare the model
        var viewModel = new PublishPaperViewModel
        {
            AllResearchers = validResearchers, // Initialize with selected coauthors if needed
            CoauthorIds = new List<int>(), // Initialize with selected coauthors if needed
            SelectedCoauthors = new List<Researcher>(), // Initialize with selected coauthors if needed
                                                        // Additional properties for the form
        };

        return View(viewModel);
    }

    [HttpPost]
    public IActionResult PublishPaper(PublishPaperViewModel model)
    {
        if (ModelState.IsValid)
        {
            // Process the published paper, save to database, etc.
            // Use model.Title, model.Year, model.CoauthorIds, etc.
            Paper p = new Paper();
            p.publish(model);
            
            return RedirectToAction("Index", "Home"); // Redirect to a success page
        }

        // If validation fails, redisplay the view with errors
        return View(model);
    }
}
