// (c) 2023 Anonymous Author(s)
// Generated code

using System.ComponentModel.DataAnnotations;
using ConfMS.Security;using ConfMS.Privacy;
using ConfMS.Data;
using Microsoft.EntityFrameworkCore;

namespace ConfMS.Models
{
    [PersonalData]
    public class Researcher
    {
        [Key]
        public int Id { get; set; }
        
        [SecuredAttribute]
        public string? name { get; set; }
        
        
        [SecuredAttribute]
        public bool? student { get; set; }
        
        
        public User? user { get; set; }
        
        public PersonalData? data { get; set; }
        
        public List<Paper> _papers = new();

        [SecuredEndMethod]
        public List<Paper> papers()
        {
            Researcher o = Context.context.Researcher.Include(o => o._papers).Where(o => o.Id == Id).FirstOrDefault();
            return o._papers;
        }

        [SecuredEndMethod]
        public void Addpapers(Paper papers)
        {
            _papers.Add(papers);
            UpdateInContext();
        }

        [SecuredEndMethod]
        public void Removepapers(Paper papers)
        {
            _papers.Remove(papers);
            UpdateInContext();
        }
        
        
        public List<Researcher> _students = new();

        [SecuredEndMethod]
        public List<Researcher> students()
        {
            Researcher o = Context.context.Researcher.Include(o => o._students).Where(o => o.Id == Id).FirstOrDefault();
            return o._students;
        }

        [SecuredEndMethod]
        public void Addstudents(Researcher students)
        {
            _students.Add(students);
            UpdateInContext();
        }

        [SecuredEndMethod]
        public void Removestudents(Researcher students)
        {
            _students.Remove(students);
            UpdateInContext();
        }
        
        
        public List<Researcher> _advisers = new();

        [SecuredEndMethod]
        public List<Researcher> advisers()
        {
            Researcher o = Context.context.Researcher.Include(o => o._advisers).Where(o => o.Id == Id).FirstOrDefault();
            return o._advisers;
        }

        [SecuredEndMethod]
        public void Addadvisers(Researcher advisers)
        {
            _advisers.Add(advisers);
            UpdateInContext();
        }

        [SecuredEndMethod]
        public void Removeadvisers(Researcher advisers)
        {
            _advisers.Remove(advisers);
            UpdateInContext();
        }
        
        
        public List<Paper> _reviews = new();

        [SecuredEndMethod]
        public List<Paper> reviews()
        {
            Researcher o = Context.context.Researcher.Include(o => o._reviews).Where(o => o.Id == Id).FirstOrDefault();
            return o._reviews;
        }

        [SecuredEndMethod]
        public void Addreviews(Paper reviews)
        {
            _reviews.Add(reviews);
            UpdateInContext();
        }

        [SecuredEndMethod]
        public void Removereviews(Paper reviews)
        {
            _reviews.Remove(reviews);
            UpdateInContext();
        }
        
        public Researcher () 
        {}
        
        /// <summary>
        /// Recommend papers to the researcher
        /// </summary>
        /// <returns>the list of recommended papers</returns>
        [SecuredMethod(purpose = "RecommendPapers")]
        public List<Paper> recommendPapers() 
        {
            List<Paper> allPapers = Context.context.Paper.ToList();
            return CalculateRecommendations(allPapers);
        }

        private List<Paper> CalculateRecommendations(List<Paper> allPapers)
        {
            return allPapers.Where(p => !p.authors().Contains(this)).ToList();
        }

        [SecuredMethod]
        public static Researcher Create()
        {
            Researcher o = new Researcher();
            PersonalData data = new PersonalData();
            data.name = o.GetType().Name;
            o.data = data;
            o.AddInContext();
            return o;
        }
        
        [SecuredMethod]
        public void Delete()
        {
            RemoveInContext();
        }

        private void AddInContext()
        {
            Context.context.Researcher.Add(this);
            Context.context.SaveChanges();
        }

        private void RemoveInContext()
        {
            Context.context.Researcher.Remove(this);
            Context.context.SaveChanges();
        }

        private void UpdateInContext()
        {
            Context.context.Researcher.Update(this);
            Context.context.SaveChanges();
        }
    }
}