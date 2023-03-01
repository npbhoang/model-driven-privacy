#!/bin/bash

PROJECTNAME="${1}"

# Initialize project

cd ../output
rmdir -rf ${PROJECTNAME}
mkdir ${PROJECTNAME}
cd ${PROJECTNAME}

dotnet new mvc

#Installing packages
dotnet tool install -g dotnet-aspnet-codegenerator

dotnet add package Microsoft.AspNetCore.Diagnostics.EntityFrameworkCore
dotnet add package Microsoft.AspNetCore.Identity.EntityFrameworkCore
dotnet add package Microsoft.AspNetCore.Identity.UI
dotnet add package Microsoft.EntityFrameworkCore.SqlServer
dotnet add package Microsoft.EntityFrameworkCore.Tools
dotnet add package Microsoft.VisualStudio.Web.CodeGeneration.Design
dotnet add package PostSharp

# Generate all
# Copy/Overwrite generated Models into the projects
cd ../../scripts
python3 parser.py -p ${PROJECTNAME}

# Create database
cd ../output/${PROJECTNAME}
dotnet tool install --global dotnet-ef
dotnet ef migrations add "Init"
dotnet ef database update

# Scaffolding Identity services (for Login and Register)
dotnet aspnet-codegenerator identity -dc ${PROJECTNAME}.Data.ApplicationDbContext

# Build and run
dotnet build
dotnet run

$SHELL