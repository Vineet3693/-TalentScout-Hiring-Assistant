"""
Quick test script to verify Groq API key is working.
"""

import os
from dotenv import load_dotenv
from groq import Groq

# Load environment variables
load_dotenv()

def test_groq_api():
    """Test Groq API connection."""
    
    # Check if API key exists
    api_key = os.getenv("GROQ_API_KEY")
    
    if not api_key:
        print("❌ ERROR: GROQ_API_KEY not found in .env file")
        print("\n📝 Please add your API key to .env file:")
        print("   GROQ_API_KEY=your_actual_key_here")
        return False
    
    if not api_key.strip():
        print("❌ ERROR: GROQ_API_KEY is empty in .env file")
        print("\n📝 Please add your actual API key to .env file")
        return False
    
    print(f"✅ API Key found (length: {len(api_key)} characters)")
    print(f"   First 10 chars: {api_key[:10]}...")
    
    # Try to initialize Groq client
    try:
        print("\n🔄 Initializing Groq client...")
        client = Groq(api_key=api_key)
        print("✅ Groq client initialized successfully")
    except Exception as e:
        print(f"❌ ERROR initializing Groq client: {str(e)}")
        return False
    
    # Try a simple API call
    try:
        print("\n🔄 Testing API call with simple prompt...")
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "user", "content": "Say 'Hello, TalentScout!' in a friendly way."}
            ],
            max_tokens=50
        )
        
        result = response.choices[0].message.content
        print(f"✅ API call successful!")
        print(f"\n📝 Response from Groq:")
        print(f"   {result}")
        
        return True
        
    except Exception as e:
        print(f"❌ ERROR during API call: {str(e)}")
        print("\n💡 Possible issues:")
        print("   - Invalid API key")
        print("   - Network connection problems")
        print("   - Groq API service issues")
        return False

if __name__ == "__main__":
    print("=" * 60)
    print("🧪 GROQ API TEST")
    print("=" * 60)
    
    success = test_groq_api()
    
    print("\n" + "=" * 60)
    if success:
        print("✅ ALL TESTS PASSED!")
        print("\n🎯 Your Groq API is working correctly.")
        print("   You can now run the TalentScout app: py -m streamlit run app.py")
    else:
        print("❌ TEST FAILED")
        print("\n🔧 Please fix the issues above and try again.")
    print("=" * 60)
