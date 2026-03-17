#!/usr/bin/env python3
"""
Setup script to configure the AI BI Dashboard
"""

import os
import sys
from pathlib import Path

def main():
    print("=" * 70)
    print("🚀 AI Business Intelligence Dashboard - Setup")
    print("=" * 70)
    
    # Step 1: Check if .env exists
    print("\n1️⃣  Checking .env file...")
    env_path = Path(".env")
    
    if env_path.exists():
        print("   ✅ .env file found")
        with open(".env", "r") as f:
            content = f.read()
            if "GEMINI_API_KEY" in content:
                print("   ✅ GEMINI_API_KEY found")
            else:
                print("   ❌ GEMINI_API_KEY not found in .env")
                print("   📝 Adding GEMINI_API_KEY to .env...")
                api_key = input("   Enter your Gemini API key: ").strip()
                if api_key:
                    with open(".env", "a") as f:
                        f.write(f"\nGEMINI_API_KEY={api_key}\n")
                    print("   ✅ API key added to .env")
                else:
                    print("   ❌ No API key provided")
                    return False
    else:
        print("   ❌ .env file not found")
        print("   📝 Creating .env file...")
        
        api_key = input("   Enter your Gemini API key: ").strip()
        if not api_key:
            print("   ❌ No API key provided")
            print("   Get one from: https://makersuite.google.com/app/apikey")
            return False
        
        with open(".env", "w") as f:
            f.write(f"GEMINI_API_KEY={api_key}\n")
            f.write("BACKEND_HOST=0.0.0.0\n")
            f.write("BACKEND_PORT=8000\n")
            f.write("REACT_APP_API_URL=http://localhost:8000\n")
            f.write("DATABASE_PATH=business_data.db\n")
            f.write("NODE_ENV=development\n")
            f.write("PYTHON_ENV=development\n")
        
        print("   ✅ .env file created")
    
    # Step 2: Check dependencies
    print("\n2️⃣  Checking dependencies...")
    
    required_packages = [
        "google.generativeai",
        "fastapi",
        "uvicorn",
        "dotenv",
        "pandas",
        "openpyxl"
    ]
    
    missing_packages = []
    for package in required_packages:
        try:
            __import__(package.split(".")[0])
            print(f"   ✅ {package}")
        except ImportError:
            print(f"   ❌ {package}")
            missing_packages.append(package)
    
    if missing_packages:
        print("\n   📝 Installing missing packages...")
        os.system("pip install -r requirements.txt")
    
    # Step 3: Test Gemini API
    print("\n3️⃣  Testing Gemini API...")
    
    from dotenv import load_dotenv
    load_dotenv()
    
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("   ❌ GEMINI_API_KEY not found")
        return False
    
    try:
        import google.generativeai as genai
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-pro')
        
        # Test with a simple prompt
        response = model.generate_content("Say 'Hello' in one word")
        print(f"   ✅ Gemini API working: {response.text[:30]}...")
    except Exception as e:
        print(f"   ❌ Gemini API error: {e}")
        print("   📝 Please check your API key")
        return False
    
    # Step 4: Initialize database
    print("\n4️⃣  Initializing database...")
    try:
        from database import init_database
        init_database()
        print("   ✅ Database initialized")
    except Exception as e:
        print(f"   ❌ Database error: {e}")
        return False
    
    print("\n" + "=" * 70)
    print("✅ Setup complete!")
    print("=" * 70)
    print("\n🚀 Next steps:")
    print("   1. Start backend: python main.py")
    print("   2. In new terminal, start frontend: cd ../frontend && npm start")
    print("   3. Open http://localhost:3000")
    print("   4. Start querying!")
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
