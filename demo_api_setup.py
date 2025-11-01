#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Demo script to show API key setup and usage
This creates a sample configuration for demonstration
"""

import json
import secrets
import hashlib
import time
import sys
from pathlib import Path

# Fix Windows console encoding
if sys.platform == 'win32':
    import codecs
    sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')
    sys.stderr = codecs.getwriter('utf-8')(sys.stderr.buffer, 'strict')

def main():
    print("=" * 70)
    print("Nano Banana API - Demo Setup")
    print("=" * 70)
    print()
    
    # Step 1: Create admin password in .env
    print("Step 1: Creating .env file with admin password...")
    admin_password = "demo_admin_password_123"
    
    env_content = f"""# Nano Banana API Configuration
ADMIN_PASSWORD={admin_password}
HOST=0.0.0.0
PORT=10000
"""
    
    with open(".env", "w") as f:
        f.write(env_content)
    
    print(f"✅ Admin password set to: {admin_password}")
    print(f"   (Saved in .env file)\n")
    
    # Step 2: Generate sample API keys
    print("Step 2: Generating sample API keys...")
    
    # Generate 2 sample keys
    keys_data = {"keys": {}, "enabled": False}
    
    sample_keys = []
    for i, name in enumerate(["Demo-Key-1", "Demo-Key-2"], 1):
        api_key = f"nb_{secrets.token_urlsafe(32)}"
        hashed_key = hashlib.sha256(api_key.encode()).hexdigest()
        
        keys_data["keys"][hashed_key] = {
            "name": name,
            "created": int(time.time()),
            "last_used": None,
            "usage_count": 0
        }
        
        sample_keys.append((name, api_key))
        print(f"   ✅ Generated: {name}")
    
    # Save to file
    with open("api_keys.json", "w") as f:
        json.dump(keys_data, f, indent=2)
    
    print(f"\n✅ API keys saved to: api_keys.json\n")
    
    # Step 3: Show the keys
    print("=" * 70)
    print("YOUR API KEYS (save these!)")
    print("=" * 70)
    
    for name, key in sample_keys:
        print(f"\n{name}:")
        print(f"  {key}")
    
    print("\n" + "=" * 70)
    
    # Step 4: Save keys to a file
    with open("YOUR_API_KEYS_DEMO.txt", "w") as f:
        f.write("Nano Banana API Keys\n")
        f.write("=" * 70 + "\n\n")
        f.write(f"Admin Password: {admin_password}\n\n")
        for name, key in sample_keys:
            f.write(f"{name}:\n{key}\n\n")
        f.write("Include the API key in the X-API-Key header for all requests.\n")
    
    print(f"\nKeys also saved to: YOUR_API_KEYS_DEMO.txt\n")
    
    # Step 5: Show usage examples
    print("\n" + "=" * 70)
    print("USAGE EXAMPLES")
    print("=" * 70)
    
    print("\n[1] Start the server:")
    print("   python main.py")
    
    print("\n[2] Enable API key authentication:")
    print(f'''
   curl -X POST "http://localhost:10000/v1/admin/api-keys/toggle?enabled=true" \\
     -H "X-Admin-Password: {admin_password}"
''')
    
    print("[3] Generate an image (with API key):")
    print(f'''
   curl -X POST "http://localhost:10000/v1/image/generations" \\
     -H "Content-Type: application/json" \\
     -H "X-API-Key: {sample_keys[0][1]}" \\
     -d '{{"prompt": "A cute cat in space"}}'
''')
    
    print("[4] List all API keys:")
    print(f'''
   curl -X GET "http://localhost:10000/v1/admin/api-keys/list" \\
     -H "X-Admin-Password: {admin_password}"
''')
    
    print("\n[5] Test with Python:")
    print(f'''
   python example_client.py
   # Or set environment variable:
   export NANO_BANANA_API_KEY="{sample_keys[0][1]}"
   python example_client.py
''')
    
    print("\n" + "=" * 70)
    print("Demo setup complete!")
    print("=" * 70)
    print("\nNext steps:")
    print("1. Start the server: python main.py")
    print("2. Visit web interface: http://localhost:10000/web")
    print("3. View API docs: http://localhost:10000/docs")
    print("4. Read the guide: API_SETUP_GUIDE.md")
    print("\nNote: API key authentication is DISABLED by default.")
    print("   Use the toggle command above to enable it.")
    print()

if __name__ == "__main__":
    main()
