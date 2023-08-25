// (c) 2023 Anonymous Author(s)
// Generated code

using ConfMS.Data;
using ConfMS.Models;
using ConfMS.Security;
using ConfMS.Error;
using Microsoft.EntityFrameworkCore;
using Microsoft.AspNetCore.Identity;

var builder = WebApplication.CreateBuilder(args);

// Add services to the container.
var connectionString = builder.Configuration.GetConnectionString("DefaultConnection");
builder.Services.AddDbContext<ApplicationDbContext>(options =>
    options.UseSqlServer(connectionString));
builder.Services.AddDatabaseDeveloperPageExceptionFilter();

builder.Services.AddDefaultIdentity<User>(options => options.SignIn.RequireConfirmedAccount = false)
    .AddRoles<Role>()
    .AddEntityFrameworkStores<ApplicationDbContext>();
builder.Services.AddControllersWithViews();

// Adding singleton context to get the caller
builder.Services.AddSingleton<IHttpContextAccessor, HttpContextAccessor>();

var app = builder.Build();

app.UseExceptionHandler("/Home/Error");
app.UseMiddleware<ErrorHandlingMiddleware>();

// Configure the HTTP request pipeline.
if (app.Environment.IsDevelopment())
{
    app.UseMigrationsEndPoint();
}
else
{
    // The default HSTS value is 30 days. You may want to change this for production scenarios, see https://aka.ms/aspnetcore-hsts.
    app.UseHsts();
}

app.UseHttpsRedirection();
app.UseStaticFiles();

app.UseRouting();

app.UseAuthentication();
app.UseAuthorization();

app.MapControllerRoute(
    name: "default",
    pattern: "{controller=Home}/{action=Index}/{id?}");

app.MapControllerRoute(
    name: "assignReviewers",
    pattern: "AssignReviewers",
    defaults: new { controller = "Paper", action = "AssignReviewers" });

app.MapControllerRoute(
    name: "publishPaper",
    pattern: "PublishPaper",
    defaults: new { controller = "Paper", action = "PublishPaper" });

app.MapControllerRoute(
    name: "recommendPapers",
    pattern: "RecommendPapers",
    defaults: new { controller = "Researcher", action = "RecommendPapers" });

app.MapRazorPages();

app.Run();