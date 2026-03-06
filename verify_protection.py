"""
Verification script for the protected version of WT-Desal Lab.
This script checks that the encryption is working properly.
"""

import sys

def verify_protection():
    print("=" * 60)
    print("    WT-DESAL LAB - PROTECTION VERIFICATION")
    print("=" * 60)
    
    # Check 1: Verify encrypted files exist
    print("\n[1] Checking encrypted files...")
    try:
        with open("app.py", "r") as f:
            content = f.read()
            if "Pyarmor" in content and "__pyarmor__" in content:
                print("    [OK] app.py is ENCRYPTED")
            else:
                print("    [FAIL] app.py is NOT encrypted!")
                return False
    except Exception as e:
        print(f"    [FAIL] Error reading app.py: {e}")
        return False
    
    try:
        with open("pages/info_page.py", "r") as f:
            content = f.read()
            if "Pyarmor" in content and "__pyarmor__" in content:
                print("    [OK] pages/info_page.py is ENCRYPTED")
            else:
                print("    [FAIL] pages/info_page.py is NOT encrypted!")
                return False
    except Exception as e:
        print(f"    [FAIL] Error reading info_page.py: {e}")
        return False
    
    # Check 2: Verify runtime exists
    print("\n[2] Checking PyArmor runtime...")
    try:
        import pyarmor_runtime_000000
        print("    [OK] PyArmor runtime is available")
    except ImportError as e:
        print(f"    [FAIL] PyArmor runtime not found: {e}")
        return False
    
    # Check 3: Try to import the encrypted module
    print("\n[3] Testing encrypted module import...")
    try:
        # This will trigger the PyArmor decryption
        import app
        print("    [OK] Encrypted app module imported successfully")
        
        # Check if App class exists
        if hasattr(app, 'App'):
            print("    [OK] App class is accessible")
        else:
            print("    [FAIL] App class not found in module")
            return False
            
    except Exception as e:
        print(f"    [FAIL] Failed to import encrypted module: {e}")
        return False
    
    # Check 4: Try to import info_page
    print("\n[4] Testing encrypted info_page import...")
    try:
        from pages import info_page
        print("    [OK] Encrypted info_page module imported successfully")
        
        if hasattr(info_page, 'InfoPage'):
            print("    [OK] InfoPage class is accessible")
        else:
            print("    [FAIL] InfoPage class not found in module")
            return False
            
    except Exception as e:
        print(f"    [FAIL] Failed to import encrypted info_page: {e}")
        return False
    
    print("\n" + "=" * 60)
    print("    [SUCCESS] ALL PROTECTION CHECKS PASSED!")
    print("=" * 60)
    print("\nThe protected application is ready to use.")
    print("Run 'python main.py' to start the application.")
    print("=" * 60)
    return True

if __name__ == "__main__":
    success = verify_protection()
    sys.exit(0 if success else 1)
