using System;
using System.Collections.Generic;
using System.Collections.Immutable;
using System.Linq;
using System.Security.Claims;
using System.Threading.Tasks;
using Microsoft.AspNetCore.Identity;
using Microsoft.AspNetCore.Mvc;
using Microsoft.AspNetCore.Mvc.Rendering;
using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Internal;
using Microsoft.VisualBasic;
using {{projectname}}.Data;
using {{projectname}}.Models;
using {{projectname}}.Privacy;

namespace {{projectname}}.Controllers
{
    public class CollectConsentController : Controller
    {
        private readonly ApplicationDbContext _context;

        public CollectConsentController(ApplicationDbContext context)
        {
            _context = context;
        }

        public async Task<IActionResult> Index()
        {
            var userId = User.FindFirstValue(ClaimTypes.NameIdentifier);
            if (userId == null)
            {
                return View(new List<Policy>());
            }
            else
            {
                {{ sm.userClass }} user = Context.GetCurrentUser();
                if (user == null)
                {
                    return View(new List<Policy>());
                }
                else
                {
                    List<Policy> PolicyList = Context.getPolicy();
                    PolicyList.ForEach(policy =>
                    {
                        policy.addDecision(userId);
                        policy.setData();
                    });
                    return View(PolicyList);
                }
            }
        }

        public async Task<IActionResult> Accept(Policy policy)
        {
            policy.accept();
            return RedirectToAction(nameof(Index), "CollectConsent");
        }

        public async Task<IActionResult> Reject(Policy policy)
        {
            policy.reject();
            return RedirectToAction(nameof(Index), "CollectConsent");
        }

        public ActionResult Return()
        {
            return RedirectToAction(nameof(Index), "Home");
        }

     }
}
