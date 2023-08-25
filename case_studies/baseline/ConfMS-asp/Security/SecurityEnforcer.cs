// (c) 2023 Anonymous Author(s)
// Generated code

using ConfMS.Data;
using ConfMS.Models;
using ConfMS.Error;
using UnauthorizedAccessException = ConfMS.Error.UnauthorizedAccessException;

namespace ConfMS.Security
{
    public class SecurityEnforcer
    {
        // Authorization checks
        public static void AuthorizationCheckCreateObject(string entity)
        {
            User caller = Context.GetCurrentUser();
            Role? role = Context.GetRole(caller);
            bool res = false;
            if (role == null) {
                throw new UnauthorizedAccessException("No access right for create object of class " + entity);
            }
            if (role.Name == "Visitor")
            {
                res = AuthorizationCheckCreateObjectVisitor(entity, caller);
            }
            if (role.Name == "Chair")
            {
                res = AuthorizationCheckCreateObjectChair(entity, caller);
            }
            if (role.Name == "PC")
            {
                res = AuthorizationCheckCreateObjectPC(entity, caller);
            }
            if (role.Name == "Normal")
            {
                res = AuthorizationCheckCreateObjectNormal(entity, caller);
            }
            if (!res) 
            {
                throw new UnauthorizedAccessException("No access right for create object of class " + entity);
            }
        }

        private static bool AuthorizationCheckCreateObjectVisitor(string entity, User? caller)
        {
            return false;
        }
        private static bool AuthorizationCheckCreateObjectChair(string entity, User? caller)
        {
            if (AuthorizationCheckCreateObjectPC(entity, caller)) 
            { 
                return true;
            }
            return false;
        }
        private static bool AuthorizationCheckCreateObjectPC(string entity, User? caller)
        {
            if (AuthorizationCheckCreateObjectNormal(entity, caller)) 
            { 
                return true;
            }
            return false;
        }
        private static bool AuthorizationCheckCreateObjectNormal(string entity, User? caller)
        {
            if (entity == "Paper")
            {
                //TODO: Implement OCL constraint: true
                return true;
            }
            return false;
        }
            
        public static void AuthorizationCheckReadAttribute(string entity, string attribute, object self)
        {
            User caller = Context.GetCurrentUser();
            Role? role = Context.GetRole(caller);
            bool res = false;
            if (role == null) {
                throw new UnauthorizedAccessException("No access right for read attribute " + attribute + " of class " + entity);
            }
            if (role.Name == "Visitor")
            {
                res = AuthorizationCheckReadAttributeVisitor(entity, attribute, self, caller);
            }
            if (role.Name == "Chair")
            {
                res = AuthorizationCheckReadAttributeChair(entity, attribute, self, caller);
            }
            if (role.Name == "PC")
            {
                res = AuthorizationCheckReadAttributePC(entity, attribute, self, caller);
            }
            if (role.Name == "Normal")
            {
                res = AuthorizationCheckReadAttributeNormal(entity, attribute, self, caller);
            }
            if (!res)
            {
                throw new UnauthorizedAccessException("No access right for read attribute " + attribute + " of class " + entity);
            }
        }

        private static bool AuthorizationCheckReadAttributeVisitor(string entity, string attribute, object self, User? caller)
        {
            return false;
        }
        private static bool AuthorizationCheckReadAttributeChair(string entity, string attribute, object self, User? caller)
        {
            if (AuthorizationCheckReadAttributePC(entity, attribute, self, caller))
            { 
                return true;
            }
            return false;
        }
        private static bool AuthorizationCheckReadAttributePC(string entity, string attribute, object self, User? caller)
        {
            if (AuthorizationCheckReadAttributeNormal(entity, attribute, self, caller))
            { 
                return true;
            }
            return false;
        }
        private static bool AuthorizationCheckReadAttributeNormal(string entity, string attribute, object self, User? caller)
        {
            if (entity == "Researcher" && attribute == "name")
            {
                //TODO: Implement OCL constraint: true
                return true;
            }
            if (entity == "Paper" && attribute == "title")
            {
                //TODO: Implement OCL constraint: true
                return true;
            }
            if (entity == "Paper" && attribute == "year")
            {
                //TODO: Implement OCL constraint: true
                return true;
            }
            return false;
        }

        public static void AuthorizationCheckUpdateAttribute(string entity, string attribute, object self, object value)
        {
            User caller = Context.GetCurrentUser();
            Role? role = Context.GetRole(caller);
            bool res = false;
            if (role == null) {
                throw new UnauthorizedAccessException("No access right for update attribute " + attribute + " of class " + entity + " with value " + value.ToString());
            }
            if (role.Name == "Visitor")
            {
                res = AuthorizationCheckUpdateAttributeVisitor(entity, attribute, self ,value, caller);
            }
            if (role.Name == "Chair")
            {
                res = AuthorizationCheckUpdateAttributeChair(entity, attribute, self ,value, caller);
            }
            if (role.Name == "PC")
            {
                res = AuthorizationCheckUpdateAttributePC(entity, attribute, self ,value, caller);
            }
            if (role.Name == "Normal")
            {
                res = AuthorizationCheckUpdateAttributeNormal(entity, attribute, self ,value, caller);
            }
            if (!res)
            {
                throw new UnauthorizedAccessException("No access right for update attribute " + attribute + " of class " + entity + " with value " + value.ToString());
            }
        }

        private static bool AuthorizationCheckUpdateAttributeVisitor(string entity, string attribute, object value, object self, User? caller)
        {
            return false;
        }
        private static bool AuthorizationCheckUpdateAttributeChair(string entity, string attribute, object value, object self, User? caller)
        {
            if (AuthorizationCheckUpdateAttributePC(entity, attribute, value, self, caller)) 
            { 
                return true;
            }
            return false;
        }
        private static bool AuthorizationCheckUpdateAttributePC(string entity, string attribute, object value, object self, User? caller)
        {
            if (AuthorizationCheckUpdateAttributeNormal(entity, attribute, value, self, caller)) 
            { 
                return true;
            }
            return false;
        }
        private static bool AuthorizationCheckUpdateAttributeNormal(string entity, string attribute, object value, object self, User? caller)
        {
            if (entity == "Paper" && attribute == "title")
            {
                //TODO: Implement OCL constraint: true
                return true;
            }
            if (entity == "Paper" && attribute == "year")
            {
                //TODO: Implement OCL constraint: true
                return true;
            }
            return false;
        }
    
        public static void AuthorizationCheckDeleteObject(string entity, object self)
        {
            User caller = Context.GetCurrentUser();
            Role? role = Context.GetRole(caller);
            bool res = false;
            if (role == null) {
                throw new UnauthorizedAccessException("No access right for delete object of class " + entity);
            }
            if (role.Name == "Visitor")
            {
                res = AuthorizationCheckDeleteObjectVisitor(entity, self, caller);
            }
            if (role.Name == "Chair")
            {
                res = AuthorizationCheckDeleteObjectChair(entity, self, caller);
            }
            if (role.Name == "PC")
            {
                res = AuthorizationCheckDeleteObjectPC(entity, self, caller);
            }
            if (role.Name == "Normal")
            {
                res = AuthorizationCheckDeleteObjectNormal(entity, self, caller);
            }
            if (!res)
            {
                throw new UnauthorizedAccessException("No access right for delete object of class " + entity);
            }
        }

        private static bool AuthorizationCheckDeleteObjectVisitor(string entity, object self, User? caller)
        {
            return false;
        }
        private static bool AuthorizationCheckDeleteObjectChair(string entity, object self, User? caller)
        {
            if (AuthorizationCheckDeleteObjectPC(entity, self, caller)) 
            { 
                return true;
            }
            return false;
        }
        private static bool AuthorizationCheckDeleteObjectPC(string entity, object self, User? caller)
        {
            if (AuthorizationCheckDeleteObjectNormal(entity, self, caller)) 
            { 
                return true;
            }
            return false;
        }
        private static bool AuthorizationCheckDeleteObjectNormal(string entity, object self, User? caller)
        {
            return false;
        }
        
        public static void AuthorizationCheckAddAssociationEnd(string entity, string end, object self, object target)
        {
            User caller = Context.GetCurrentUser();
            Role? role = Context.GetRole(caller);
            bool res = false;
            if (role == null) {
                throw new UnauthorizedAccessException("No access right for add new object to association end " + end + " of class " + entity);
            }
            if (role.Name == "Visitor")
            {
                res = AuthorizationCheckAddAssociationEndVisitor(entity, end, self, target, caller);
            }
            if (role.Name == "Chair")
            {
                res = AuthorizationCheckAddAssociationEndChair(entity, end, self, target, caller);
            }
            if (role.Name == "PC")
            {
                res = AuthorizationCheckAddAssociationEndPC(entity, end, self, target, caller);
            }
            if (role.Name == "Normal")
            {
                res = AuthorizationCheckAddAssociationEndNormal(entity, end, self, target, caller);
            }
            if (!res)
            {
                throw new UnauthorizedAccessException("No access right for add new object to association end " + end + " of class " + entity);
            }
        }

        private static bool AuthorizationCheckAddAssociationEndVisitor(string entity, string end, object self, object target, User? caller)
        {
            return false;
        }
        private static bool AuthorizationCheckAddAssociationEndChair(string entity, string end, object self, object target, User? caller)
        {
            if (AuthorizationCheckAddAssociationEndPC(entity, end, self, target, caller)) 
            { 
                return true;
            }
            return false;
        }
        private static bool AuthorizationCheckAddAssociationEndPC(string entity, string end, object self, object target, User? caller)
        {
            if (AuthorizationCheckAddAssociationEndNormal(entity, end, self, target, caller)) 
            { 
                return true;
            }
            return false;
        }
        private static bool AuthorizationCheckAddAssociationEndNormal(string entity, string end, object self, object target, User? caller)
        {
            if (entity == "Paper" && end == "authors")
            {
                //TODO: Implement OCL constraint: true
                return true;
            }
            if (entity == "Paper" && end == "reviewers")
            {
                //TODO: Implement OCL constraint: true
                return true;
            }
            return false;
        }

        public static void AuthorizationCheckRemoveAssociationEnd(string entity, string end, object self, object target)
{
            User caller = Context.GetCurrentUser();
            Role? role = Context.GetRole(caller);
            bool res = false;
            if (role == null) {
                throw new UnauthorizedAccessException("No access right for remove object of association end " + end + " of class " + entity);
            }
            if (role.Name == "Visitor")
            {
                res = AuthorizationCheckRemoveAssociationEndVisitor(entity, end, self, target, caller);
            }
            if (role.Name == "Chair")
            {
                res = AuthorizationCheckRemoveAssociationEndChair(entity, end, self, target, caller);
            }
            if (role.Name == "PC")
            {
                res = AuthorizationCheckRemoveAssociationEndPC(entity, end, self, target, caller);
            }
            if (role.Name == "Normal")
            {
                res = AuthorizationCheckRemoveAssociationEndNormal(entity, end, self, target, caller);
            }
            if (!res)
            {
                throw new UnauthorizedAccessException("No access right for remove object of association end " + end + " of class " + entity);
            }
        }

        private static bool AuthorizationCheckRemoveAssociationEndVisitor(string entity, string end, object self, object target, User? caller)
        {
            return false;
        }
        private static bool AuthorizationCheckRemoveAssociationEndChair(string entity, string end, object self, object target, User? caller)
        {
            if (AuthorizationCheckRemoveAssociationEndPC(entity, end, self, target, caller)) 
            { 
                return true;
            }
            return false;
        }
        private static bool AuthorizationCheckRemoveAssociationEndPC(string entity, string end, object self, object target, User? caller)
        {
            if (AuthorizationCheckRemoveAssociationEndNormal(entity, end, self, target, caller)) 
            { 
                return true;
            }
            return false;
        }
        private static bool AuthorizationCheckRemoveAssociationEndNormal(string entity, string end, object self, object target, User? caller)
        {
            return false;
        }

        public static void AuthorizationCheckReadAssociationEnd(string entity, string end, object self)
{
            User caller = Context.GetCurrentUser();
            Role? role = Context.GetRole(caller);
            bool res = false;
            if (role == null) {
                throw new UnauthorizedAccessException("No access right for read association end " + end + " of class " + entity);
            }
            if (role.Name == "Visitor")
            {
                res = AuthorizationCheckReadAssociationEndVisitor(entity, end, self, caller);
            }
            if (role.Name == "Chair")
            {
                res = AuthorizationCheckReadAssociationEndChair(entity, end, self, caller);
            }
            if (role.Name == "PC")
            {
                res = AuthorizationCheckReadAssociationEndPC(entity, end, self, caller);
            }
            if (role.Name == "Normal")
            {
                res = AuthorizationCheckReadAssociationEndNormal(entity, end, self, caller);
            }
            if (!res)
            {
                throw new UnauthorizedAccessException("No access right for read association end " + end + " of class " + entity);
            }
        }

        private static bool AuthorizationCheckReadAssociationEndVisitor(string entity, string end, object self, User? caller)
        {
            return false;
        }
        private static bool AuthorizationCheckReadAssociationEndChair(string entity, string end, object self, User? caller)
        {
            if (AuthorizationCheckReadAssociationEndPC(entity, end, self, caller)) 
            { 
                return true;
            }
            return false;
        }
        private static bool AuthorizationCheckReadAssociationEndPC(string entity, string end, object self, User? caller)
        {
            if (AuthorizationCheckReadAssociationEndNormal(entity, end, self, caller)) 
            { 
                return true;
            }
            return false;
        }
        private static bool AuthorizationCheckReadAssociationEndNormal(string entity, string end, object self, User? caller)
        {
            if (entity == "Paper" && end == "authors")
            {
                //TODO: Implement OCL constraint: true
                return true;
            }
            if (entity == "Researcher" && end == "papers")
            {
                //TODO: Implement OCL constraint: true
                return true;
            }
            if (entity == "Paper" && end == "reviewers")
            {
                //TODO: Implement OCL constraint: true
                return true;
            }
            return false;
        }

        public static void AuthorizationCheckExecuteMethod(string entity, string methodName, object self)
        {
            User caller = Context.GetCurrentUser();
            Role? role = Context.GetRole(caller);
            bool res = false;
            if (role == null) {
                throw new UnauthorizedAccessException("No access right for execute method " + methodName + " of " + entity);
            }
            if (role.Name == "Visitor")
            {
                res = AuthorizationCheckExecuteMethodVisitor(entity, methodName, self, caller);
            }
            if (role.Name == "Chair")
            {
                res = AuthorizationCheckExecuteMethodChair(entity, methodName, self, caller);
            }
            if (role.Name == "PC")
            {
                res = AuthorizationCheckExecuteMethodPC(entity, methodName, self, caller);
            }
            if (role.Name == "Normal")
            {
                res = AuthorizationCheckExecuteMethodNormal(entity, methodName, self, caller);
            }
            if (!res)
            {
                throw new UnauthorizedAccessException("No access right for execute method " + methodName + " of " + entity);
            }
        }

        private static bool AuthorizationCheckExecuteMethodVisitor(string entity, string methodName, object self, User? caller)
        {
            return false;
        }
        private static bool AuthorizationCheckExecuteMethodChair(string entity, string methodName, object self, User? caller)
        {
            if (AuthorizationCheckExecuteMethodPC(entity, methodName, self, caller)) 
            { 
                return true;
            }
            return false;
        }
        private static bool AuthorizationCheckExecuteMethodPC(string entity, string methodName, object self, User? caller)
        {
            if (AuthorizationCheckExecuteMethodNormal(entity, methodName, self, caller)) 
            { 
                return true;
            }
            return false;
        }
        private static bool AuthorizationCheckExecuteMethodNormal(string entity, string methodName, object self, User? caller)
        {
            if (entity == "Paper" && methodName == "publish")
            {
                //TODO: Implement OCL constraint: true
                return true;
            }
            if (entity == "Paper" && methodName == "assignReviewer")
            {
                //TODO: Implement OCL constraint: true
                return true;
            }
            if (entity == "Researcher" && methodName == "recommendPapers")
            {
                //TODO: Implement OCL constraint: true
                return true;
            }
            return false;
        }
    }
}