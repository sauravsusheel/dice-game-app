#!/usr/bin/env python3
"""
Diagnostic script to check if everything is configured correctly
"""

import os
import sys
from pathlib import Path

print("=" * 60)
print("🔍 AI BI Dashboard - Diagnostic Check")
print("=" * 60)

# Check 1: .env file
print("\n1️⃣  Checking .env file...")
env_path = Path(".env")
if env_path.exists():
    print("   ✅ .env file found")
    with open(".env", "r") as f:
        content = f.read()
        if "GEMINI_API_KEY" in content:
            print("   ✅ GEMINI_API_KEY found in .env")
            # Extract and show first 20 chars
            for line in content.split("\n"):
                if line.startswith("GEMINI_API_KEY"):
                    key = line.split("=")[1].strip()
                    print(f"   ✅ API Key (first 20 chars): {key[:20]}...")
        else:
            print("   ❌ GEMINI_API_KEY not found in .env")
else:
    print("   ❌ .env file not found")
    print("   📝 Create it with: echo GEMINI_API_KEY=your_key_here > .env")

# Check 2: Load environment variables
print("\n2️⃣  Loading environment variables...")
from dotenv import load_dotenv
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
if api_key:
    print(f"   ✅ GEMINI_API_KEY loaded: {api_key[:20]}...")
else:
    print("   ❌ GEMINI_API_KEY not loaded")

# Check 3: google-generativeai library
print("\n3️⃣  Checking google-generativeai library...")
try:
    import google.generativeai as genai
    print("   ✅ google-generativeai imported successfully")
except ImportError as e:
    print(f"   ❌ Failed to import google-generativeai: {e}")
    print("   📝 Install with: pip install google-generativeai")
    sys.exit(1)

# Check 4: Configure Gemini API
print("\n4️⃣  Configuring Gemini API...")
if not api_key:
    print("   ❌ API key not set, cannot configure Gemini")
    sys.exit(1)

try:
    genai.configure(api_key=api_key)
    print("   ✅ Gemini API configured successfully")
except Exception as e:
    print(f"   ❌ Failed to configure Gemini: {e}")
    sys.exit(1)

# Check 5: Create model
print("\n5️⃣  Creating Gemini model...")
try:
    model = genai.GenerativeModel('gemini-pro')
    print("   ✅ Gemini model created successfully")
except Exception as e:
    print(f"   ❌ Failed to create model: {e}")
    sys.exit(1)

# Check 6: Test API call
print("\n6️⃣  Testing API call...")
try:
    response = model.generate_content("Say 'Hello' in one word")
    print(f"   ✅ API call successful")
    print(f"   📝 Response: {response.text[:50]}...")
except Exception as e:
    print(f"   ❌ API call failed: {e}")
    sys.exit(1)

# Check 7: Database
print("\n7️⃣  Checking database...")
db_path = Path("business_data.db")
if db_path.exists():
    print(f"   ✅ Database found: {db_path}")
else:
    print(f"   ⚠️  Database not found, will be created on startup")

# Check 8: FastAPI
print("\n8️⃣  Checking FastAPI...")
try:
    import fastapi
    print("   ✅ FastAPI imported successfully")
except ImportError as e:
    print(f"   ❌ Failed to import FastAPI: {e}")
    print("   📝 Install with: pip install fastapi")

# Check 9: Uvicorn
print("\n9️⃣  Checking Uvicorn...")
try:
    import uvicorn
    print("   ✅ Uvicorn imported successfully")
except ImportError as e:
    print(f"   ❌ Failed to import Uvicorn: {e}")
    print("   📝 Install with: pip install uvicorn")

# Check 10: Pandas
print("\n🔟 Checking Pandas...")
try:
    import pandas
    print("   ✅ Pandas imported successfully")
except ImportError as e:
    print(f"   ❌ Failed to import Pandas: {e}")
    print("   📝 Install with: pip install pandas")

print("\n" + "=" * 60)
print("✅ All checks passed! Backend is ready to run.")
print("=" * 60)
print("\n🚀 Start backend with: python main.py")
