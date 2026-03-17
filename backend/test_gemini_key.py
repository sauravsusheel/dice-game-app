#!/usr/bin/env python3
"""
Test script to verify Gemini API key is working
"""

import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

print("=" * 60)
print("GEMINI API KEY TEST")
print("=" * 60)

if not GEMINI_API_KEY:
    print("❌ ERROR: GEMINI_API_KEY not found in .env file")
    exit(1)

print(f"✓ API Key found: {GEMINI_API_KEY[:10]}...{GEMINI_API_KEY[-10:]}")
print(f"✓ API Key length: {len(GEMINI_API_KEY)}")

try:
    # Configure Gemini
    genai.configure(api_key=GEMINI_API_KEY)
    print("✓ Gemini API configured")
    
    # Try to generate content
    model = genai.GenerativeModel("gemini-2.0-flash")
    print("✓ Model loaded: gemini-2.0-flash")
    
    # Simple test prompt
    response = model.generate_content("Say 'Hello, Zippy is working!' in one sentence.")
    
    if response and response.text:
        print(f"✓ API Response: {response.text}")
        print("\n" + "=" * 60)
        print("✅ SUCCESS: API KEY IS WORKING!")
        print("=" * 60)
    else:
        print("❌ ERROR: No response from API")
        exit(1)
        
except Exception as e:
    print(f"❌ ERROR: {str(e)}")
    print("\n" + "=" * 60)
    print("❌ FAILED: API KEY IS NOT WORKING")
    print("=" * 60)
    exit(1)
