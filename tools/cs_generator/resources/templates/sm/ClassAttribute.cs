namespace {{projectname}}.Security
{
    [System.AttributeUsage(System.AttributeTargets.Class |
                           System.AttributeTargets.Struct,
                           AllowMultiple = true)  // multiuse attribute  
    ]
    public class ClassAttribute : System.Attribute
    {
    }
}
