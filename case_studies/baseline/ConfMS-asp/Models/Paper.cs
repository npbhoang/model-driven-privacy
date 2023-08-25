// (c) 2023 Anonymous Author(s)
// Generated code

using System.ComponentModel.DataAnnotations;
using ConfMS.Security;
using ConfMS.Data;
using Microsoft.EntityFrameworkCore;

namespace ConfMS.Models
{
    
    public class Paper
    {
        [Key]
        public int Id { get; set; }
        
        [SecuredAttribute]
        public string? title { get; set; }
        
        
        [SecuredAttribute]
        public long? year { get; set; }
        
        
        [SecuredAttribute]
        public bool? published { get; set; }
        
        
        public List<Researcher> _authors = new();

        [SecuredEndMethod]
        public List<Researcher> authors()
        {
            Paper o = Context.context.Paper.Include(o => o._authors).Where(o => o.Id == Id).FirstOrDefault();
            return o._authors;
        }

        [SecuredEndMethod]
        public void Addauthors(Researcher authors)
        {
            _authors.Add(authors);
            UpdateInContext();
        }

        [SecuredEndMethod]
        public void Removeauthors(Researcher authors)
        {
            _authors.Remove(authors);
            UpdateInContext();
        }
        
        
        public List<Researcher> _reviewers = new();

        [SecuredEndMethod]
        public List<Researcher> reviewers()
        {
            Paper o = Context.context.Paper.Include(o => o._reviewers).Where(o => o.Id == Id).FirstOrDefault();
            return o._reviewers;
        }

        [SecuredEndMethod]
        public void Addreviewers(Researcher reviewers)
        {
            _reviewers.Add(reviewers);
        }

        [SecuredEndMethod]
        public void Removereviewers(Researcher reviewers)
        {
            _reviewers.Remove(reviewers);
        }
        
        public Paper () 
        {}

        /// <summary>
        /// Publish the paper
        /// </summary>
        [SecuredMethod(purpose = "PublishPaper")]
        public void publish(PublishPaperViewModel model)
        {
            this.Create();
            this.title = model.Title;
            this.year = model.Year;

            List<int> selectedCoauthorIds = model.CoauthorIds;
            List<Researcher> selectedCoauthors = Context.context.Researcher.Where(r => selectedCoauthorIds.Contains(r.Id)).ToList();
            selectedCoauthors.ForEach(this.Addauthors);
            UpdateInContext();
        }

        /// <summary>
        /// Assign reviewer to the paper
        /// </summary>
        /// <param name="researcher">the assigned researcher that reviews the paper</param>
        [SecuredMethod(purpose = "AssignReviewer")]
        public void assignReviewer(List<int> candidateIds)
        {
            List<Researcher> candidates = Context.context.Researcher.Where(r => candidateIds.Contains(r.Id)).ToList();
            candidates.ForEach(Addreviewers);
            UpdateInContext();
        }


        [SecuredMethod]
        public void Create()
        {

        }
        
        [SecuredMethod]
        public void Delete()
        {
            RemoveInContext();
        }

        private void RemoveInContext()
        {
            Context.context.Paper.Remove(this);
            Context.context.SaveChanges();
        }

        private void UpdateInContext()
        {
            if (Context.context.Entry(this).State == EntityState.Added)
            {
                Context.context.Paper.Add(this);

            }
            else
            {
                Context.context.Paper.Update(this);
            }
            Context.context.SaveChanges();
        }
    }
}