namespace {{projectname}}.Privacy
{
    [Serializable]
    public class PrivacyException : Exception
    {
        public PrivacyException() : base() { }
        public PrivacyException(string message) : base(message) { }
        public PrivacyException(string message, Exception inner) : base(message, inner) { }
    }
}
