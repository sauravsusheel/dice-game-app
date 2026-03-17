#!/usr/bin/env python3
"""
Face Authentication System Verification Script
Checks all components are properly installed and configured
"""

import sys
import os
from pathlib import Path

def check_python_version():
    """Check Python version"""
    print("\n📌 Checking Python Version...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print(f"✅ Python {version.major}.{version.minor}.{version.micro} - OK")
        return True
    else:
        print(f"❌ Python {version.major}.{version.minor} - Need 3.8+")
        return False

def check_dependencies():
    """Check if all required packages are installed"""
    print("\n📌 Checking Python Dependencies...")
    
    required_packages = {
        'fastapi': 'FastAPI',
        'uvicorn': 'Uvicorn',
        'face_recognition': 'Face Recognition',
        'cv2': 'OpenCV',
        'jwt': 'PyJWT',
        'pydantic': 'Pydantic',
        'dotenv': 'Python-dotenv',
        'PIL': 'Pillow',
    }
    
    all_ok = True
    for package, name in required_packages.items():
        try:
            __import__(package)
            print(f"✅ {name} - OK")
        except ImportError:
            print(f"❌ {name} - NOT INSTALLED")
            all_ok = False
    
    return all_ok

def check_env_file():
    """Check if .env file exists and has API key"""
    print("\n📌 Checking Environment Configuration...")
    
    env_path = Path('.env')
    if not env_path.exists():
        print("❌ .env file not found")
        return False
    
    print("✅ .env file exists")
    
    with open(env_path, 'r') as f:
        content = f.read()
        if 'GEMINI_API_KEY' in content:
            print("✅ GEMINI_API_KEY configured")
            return True
        else:
            print("⚠️  GEMINI_API_KEY not found in .env")
            return False

def check_database():
    """Check if auth database can be initialized"""
    print("\n📌 Checking Database Setup...")
    
    try:
        from auth_database import init_auth_database
        init_auth_database()
        print("✅ Authentication database initialized")
        return True
    except Exception as e:
        print(f"❌ Database initialization failed: {e}")
        return False

def check_face_recognition():
    """Check if face recognition service works"""
    print("\n📌 Checking Face Recognition Service...")
    
    try:
        from face_recognition_service import detect_face_in_image
        print("✅ Face recognition service loaded")
        return True
    except Exception as e:
        print(f"❌ Face recognition service failed: {e}")
        return False

def check_token_service():
    """Check if token service works"""
    print("\n📌 Checking Token Service...")
    
    try:
        from token_service import generate_token, verify_token
        
        # Generate test token
        token = generate_token(1, "TEST001")
        if not token:
            print("❌ Token generation failed")
            return False
        
        print("✅ Token generation works")
        
        # Verify test token
        payload = verify_token(token)
        if not payload:
            print("❌ Token verification failed")
            return False
        
        print("✅ Token verification works")
        return True
    except Exception as e:
        print(f"❌ Token service failed: {e}")
        return False

def check_api_endpoints():
    """Check if API endpoints are defined"""
    print("\n📌 Checking API Endpoints...")
    
    try:
        from main import app
        
        routes = [route.path for route in app.routes]
        
        required_routes = [
            '/api/auth/signup',
            '/api/auth/login',
            '/api/auth/verify-token'
        ]
        
        all_ok = True
        for route in required_routes:
            if route in routes:
                print(f"✅ {route} - OK")
            else:
                print(f"❌ {route} - NOT FOUND")
                all_ok = False
        
        return all_ok
    except Exception as e:
        print(f"❌ API endpoint check failed: {e}")
        return False

def main():
    """Run all checks"""
    print("=" * 60)
    print("  FACE AUTHENTICATION SYSTEM - VERIFICATION")
    print("=" * 60)
    
    checks = [
        ("Python Version", check_python_version),
        ("Dependencies", check_dependencies),
        ("Environment", check_env_file),
        ("Database", check_database),
        ("Face Recognition", check_face_recognition),
        ("Token Service", check_token_service),
        ("API Endpoints", check_api_endpoints),
    ]
    
    results = []
    for name, check_func in checks:
        try:
            result = check_func()
            results.append((name, result))
        except Exception as e:
            print(f"❌ {name} check failed: {e}")
            results.append((name, False))
    
    # Summary
    print("\n" + "=" * 60)
    print("  VERIFICATION SUMMARY")
    print("=" * 60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} - {name}")
    
    print(f"\nTotal: {passed}/{total} checks passed")
    
    if passed == total:
        print("\n🎉 All checks passed! System is ready to use.")
        print("\nNext steps:")
        print("1. Start backend: python main.py")
        print("2. Start frontend: cd ../frontend && npm start")
        print("3. Open http://localhost:3000")
        return 0
    else:
        print("\n⚠️  Some checks failed. Please fix the issues above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
