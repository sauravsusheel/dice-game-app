#!/usr/bin/env python3
"""
Complete setup verification script
Checks all components needed for the dashboard to work
"""

import os
import sys
import subprocess
from pathlib import Path

def print_header(text):
    print("\n" + "=" * 60)
    print(f"  {text}")
    print("=" * 60)

def print_check(status, message):
    symbol = "✓" if status else "✗"
    print(f"{symbol} {message}")
    return status

def check_python_version():
    print_header("Python Version Check")
    version = sys.version_info
    status = version.major >= 3 and version.minor >= 8
    print_check(status, f"Python {version.major}.{version.minor}.{version.micro}")
    return status

def check_env_file():
    print_header("Environment File Check")
    env_path = Path(".env")
    
    if not env_path.exists():
        print_check(False, ".env file not found")
        return False
    
    print_check(True, ".env file found")
    
    # Check for API key
    with open(env_path, 'r') as f:
        content = f.read()
        has_key = "GEMINI_API_KEY" in content
        print_check(has_key, "GEMINI_API_KEY configured")
        
        if has_key:
            # Extract and validate key format
            for line in content.split('\n'):
                if line.startswith('GEMINI_API_KEY'):
                    key = line.split('=')[1].strip()
                    if key.startswith('AIza'):
                        print_check(True, f"API key format looks valid (starts with AIza)")
                    else:
                        print_check(False, f"API key format suspicious (doesn't start with AIza)")
                    return True
    
    return False

def check_dependencies():
    print_header("Python Dependencies Check")
    
    required = [
        'fastapi',
        'uvicorn',
        'python-dotenv',
        'google.generativeai',
        'pydantic',
        'pandas',
        'openpyxl'
    ]
    
    all_ok = True
    for package in required:
        try:
            __import__(package)
            print_check(True, f"{package}")
        except ImportError:
            print_check(False, f"{package} - NOT INSTALLED")
            all_ok = False
    
    if not all_ok:
        print("\n⚠️  Missing dependencies. Run:")
        print("   pip install -r requirements.txt")
    
    return all_ok

def check_database():
    print_header("Database Check")
    
    db_path = Path("business_data.db")
    if db_path.exists():
        size_mb = db_path.stat().st_size / (1024 * 1024)
        print_check(True, f"Database exists ({size_mb:.2f} MB)")
        return True
    else:
        print_check(False, "Database not found - will be created on first run")
        return False

def check_gemini_api():
    print_header("Gemini API Configuration Check")
    
    try:
        from dotenv import load_dotenv
        import google.generativeai as genai
        
        load_dotenv()
        api_key = os.getenv("GEMINI_API_KEY")
        
        if not api_key:
            print_check(False, "GEMINI_API_KEY not found in environment")
            return False
        
        print_check(True, "API key loaded from environment")
        
        # Try to configure
        try:
            genai.configure(api_key=api_key)
            print_check(True, "Gemini API configured")
            
            # Try to create model
            model = genai.GenerativeModel('gemini-pro')
            print_check(True, "Gemini model initialized")
            
            # Try a test query
            response = model.generate_content("Say 'OK' in one word")
            print_check(True, "Test query successful")
            
            return True
        except Exception as e:
            error_msg = str(e)
            if "default credentials" in error_msg.lower():
                print_check(False, "Invalid or expired API key")
                print("   → Get new key: https://makersuite.google.com/app/apikey")
            else:
                print_check(False, f"API error: {error_msg[:50]}")
            return False
    
    except Exception as e:
        print_check(False, f"Error checking API: {e}")
        return False

def check_ports():
    print_header("Port Availability Check")
    
    import socket
    
    ports = {
        8000: "Backend (FastAPI)",
        3000: "Frontend (React)"
    }
    
    for port, service in ports.items():
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        result = sock.connect_ex(('127.0.0.1', port))
        sock.close()
        
        if result == 0:
            print_check(False, f"Port {port} ({service}) - ALREADY IN USE")
        else:
            print_check(True, f"Port {port} ({service}) - Available")

def main():
    print("\n" + "=" * 60)
    print("  AI BUSINESS INTELLIGENCE DASHBOARD - SETUP VERIFICATION")
    print("=" * 60)
    
    checks = [
        ("Python Version", check_python_version),
        ("Environment File", check_env_file),
        ("Dependencies", check_dependencies),
        ("Database", check_database),
        ("Gemini API", check_gemini_api),
        ("Ports", check_ports),
    ]
    
    results = {}
    for name, check_func in checks:
        try:
            results[name] = check_func()
        except Exception as e:
            print_check(False, f"Error during {name} check: {e}")
            results[name] = False
    
    # Summary
    print_header("Summary")
    
    critical_checks = ["Python Version", "Environment File", "Dependencies", "Gemini API"]
    critical_ok = all(results.get(check, False) for check in critical_checks)
    
    if critical_ok:
        print("✓ All critical checks passed!")
        print("\nYou can now run:")
        print("  1. Backend: python backend/main.py")
        print("  2. Frontend: npm start (in frontend directory)")
    else:
        print("✗ Some critical checks failed")
        print("\nPlease fix the issues above before running the application")
    
    print("\n" + "=" * 60 + "\n")
    
    return 0 if critical_ok else 1

if __name__ == "__main__":
    sys.exit(main())
