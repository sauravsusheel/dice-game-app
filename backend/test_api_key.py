#!/usr/bin/env python3
"""
Test script to validate Gemini API key configuration
"""

import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

print("=" * 60)
print("GEMINI API KEY VALIDATION TEST")
print("=" * 60)

# Check if .env file exists
env_path = ".env"
if os.path.exists(env_path):
    print(f"✓ .env file found at: {os.path.abspath(env_path)}")
else:
    print(f"✗ .env file NOT found at: {os.path.abspath(env_path)}")
    sys.exit(1)

# Check if API key is set
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    print("✗ GEMINI_API_KEY not found in .env file")
    sys.exit(1)

print(f"✓ GEMINI_API_KEY found")
print(f"  Key length: {len(api_key)} characters")
print(f"  Key starts with: {api_key[:10]}...")

# Try to import and configure Gemini
print("\nAttempting to configure Gemini API...")
try:
    import google.generativeai as genai
    print("✓ google-generativeai library imported successfully")
except ImportError as e:
    print(f"✗ Failed to import google-generativeai: {e}")
    print("  Run: pip install google-generativeai")
    sys.exit(1)

# Configure API
try:
    genai.configure(api_key=api_key)
    print("✓ Gemini API configured successfully")
except Exception as e:
    print(f"✗ Failed to configure Gemini API: {e}")
    sys.exit(1)

# Try to create a model
print("\nAttempting to create Gemini model...")
try:
    model = genai.GenerativeModel('gemini-2.5-flash')
    print("✓ Gemini model created successfully")
except Exception as e:
    print(f"✗ Failed to create model: {e}")
    sys.exit(1)

# Try a simple test query
print("\nAttempting test query...")
try:
    response = model.generate_content("Say 'API is working' in one sentence")
    print("✓ Test query successful!")
    print(f"  Response: {response.text[:100]}")
except Exception as e:
    error_msg = str(e)
    print(f"✗ Test query failed: {error_msg}")
    
    if "default credentials" in error_msg.lower():
        print("\n⚠️  ISSUE: Invalid or expired API key")
        print("  Solution: Get a new API key from https://makersuite.google.com/app/apikey")
    elif "api_key" in error_msg.lower():
        print("\n⚠️  ISSUE: API key format error")
        print("  Solution: Verify the API key format is correct")
    elif "quota" in error_msg.lower():
        print("\n⚠️  ISSUE: API quota exceeded")
        print("  Solution: Check your Google Cloud billing and quota limits")
    
    sys.exit(1)

print("\n" + "=" * 60)
print("✓ ALL TESTS PASSED - API KEY IS VALID")
print("=" * 60)
