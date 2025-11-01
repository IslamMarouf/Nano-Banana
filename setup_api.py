#!/usr/bin/env python3
"""
Quick setup script for Nano Banana API with API key authentication

This script helps you:
1. Set an admin password
2. Generate your first API key
3. Enable API key authentication
4. Test the setup
"""

import os
import sys
import json
import secrets
import getpass
from pathlib import Path

def print_banner():
    """Print welcome banner"""
    print("=" * 70)
    print("🍌 Nano Banana API - Quick Setup")
    print("=" * 70)
    print()

def print_step(number, title):
    """Print step header"""
    print(f"\n{'='*70}")
    print(f"Step {number}: {title}")
    print('='*70)

def setup_admin_password():
    """Set up admin password"""
    print_step(1, "Set Admin Password")
    print("This password will be used to manage API keys.")
    print("⚠️  Keep this password secure!\n")
    
    while True:
        password = getpass.getpass("Enter admin password: ")
        confirm = getpass.getpass("Confirm admin password: ")
        
        if password != confirm:
            print("❌ Passwords don't match. Try again.\n")
            continue
        
        if len(password) < 8:
            print("❌ Password must be at least 8 characters. Try again.\n")
            continue
        
        break
    
    # Save to .env file
    env_file = Path(".env")
    env_content = f"ADMIN_PASSWORD={password}\nHOST=0.0.0.0\nPORT=10000\n"
    
    if env_file.exists():
        with open(env_file, 'r') as f:
            existing = f.read()
        if "ADMIN_PASSWORD=" not in existing:
            env_content = existing + "\n" + env_content
    
    with open(env_file, 'w') as f:
        f.write(env_content)
    
    # Set environment variable for current session
    os.environ['ADMIN_PASSWORD'] = password
    
    print("✅ Admin password set and saved to .env file")
    return password

def generate_first_api_key():
    """Generate the first API key"""
    print_step(2, "Generate Your First API Key")
    
    key_name = input("Enter a name for this API key (e.g., 'Production', 'Testing'): ").strip()
    if not key_name:
        key_name = "Default Key"
    
    # Generate API key
    api_key = f"nb_{secrets.token_urlsafe(32)}"
    
    # Create or load api_keys.json
    api_keys_file = Path("api_keys.json")
    if api_keys_file.exists():
        with open(api_keys_file, 'r') as f:
            api_keys_data = json.load(f)
    else:
        api_keys_data = {"keys": {}, "enabled": False}
    
    # Hash the key
    import hashlib
    hashed_key = hashlib.sha256(api_key.encode()).hexdigest()
    
    # Store the key
    import time
    api_keys_data["keys"][hashed_key] = {
        "name": key_name,
        "created": int(time.time()),
        "last_used": None,
        "usage_count": 0
    }
    
    # Save
    with open(api_keys_file, 'w') as f:
        json.dump(api_keys_data, f, indent=2)
    
    print(f"\n✅ API Key generated successfully!")
    print(f"\n{'='*70}")
    print("🔑 YOUR API KEY (save this securely!):")
    print('='*70)
    print(f"\n{api_key}\n")
    print('='*70)
    print("⚠️  IMPORTANT: This key will NOT be shown again!")
    print("   Save it in a secure location now.")
    print('='*70)
    
    # Save to a file for convenience
    with open("YOUR_API_KEY.txt", "w") as f:
        f.write(f"API Key: {api_key}\n")
        f.write(f"Name: {key_name}\n")
        f.write(f"Created: {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"\nUsage:\n")
        f.write(f"Include this in the X-API-Key header for all API requests.\n")
    
    print("\n💾 API key also saved to: YOUR_API_KEY.txt")
    
    return api_key, api_keys_data

def enable_authentication(api_keys_data):
    """Enable API key authentication"""
    print_step(3, "Enable API Key Authentication")
    
    enable = input("\nDo you want to enable API key authentication now? (y/n): ").lower().strip()
    
    if enable == 'y':
        api_keys_data["enabled"] = True
        with open("api_keys.json", 'w') as f:
            json.dump(api_keys_data, f, indent=2)
        print("✅ API key authentication ENABLED")
        print("   All requests will now require a valid API key.")
        return True
    else:
        print("⚠️  API key authentication is DISABLED")
        print("   You can enable it later using the admin endpoints.")
        return False

def show_next_steps(api_key, auth_enabled):
    """Show next steps"""
    print_step(4, "Next Steps")
    
    print("\n1️⃣  Start the server:")
    print("   python main.py")
    
    print("\n2️⃣  Access the web interface:")
    print("   http://localhost:10000/web")
    
    print("\n3️⃣  View API documentation:")
    print("   http://localhost:10000/docs")
    
    print("\n4️⃣  Test the API:")
    if auth_enabled:
        print(f'''
   curl -X POST "http://localhost:10000/v1/image/generations" \\
     -H "Content-Type: application/json" \\
     -H "X-API-Key: {api_key}" \\
     -d '{{"prompt": "A cute cat in space"}}'
        ''')
    else:
        print('''
   curl -X POST "http://localhost:10000/v1/image/generations" \\
     -H "Content-Type: application/json" \\
     -d '{"prompt": "A cute cat in space"}'
        ''')
    
    print("\n5️⃣  Use the example client:")
    print("   # Set your API key in environment")
    if auth_enabled:
        print(f"   export NANO_BANANA_API_KEY={api_key}")
    print("   python example_client.py")
    
    print("\n6️⃣  Read the full guide:")
    print("   API_SETUP_GUIDE.md")
    
    print("\n" + "="*70)
    print("🎉 Setup complete! Happy generating!")
    print("="*70)

def main():
    """Main setup flow"""
    print_banner()
    
    print("This script will help you set up API key authentication for your")
    print("Nano Banana Image Generation API server.\n")
    
    proceed = input("Continue with setup? (y/n): ").lower().strip()
    if proceed != 'y':
        print("Setup cancelled.")
        sys.exit(0)
    
    try:
        # Step 1: Admin password
        admin_password = setup_admin_password()
        
        # Step 2: Generate API key
        api_key, api_keys_data = generate_first_api_key()
        
        # Step 3: Enable authentication
        auth_enabled = enable_authentication(api_keys_data)
        
        # Step 4: Show next steps
        show_next_steps(api_key, auth_enabled)
        
    except KeyboardInterrupt:
        print("\n\n❌ Setup cancelled by user.")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n❌ Error during setup: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
