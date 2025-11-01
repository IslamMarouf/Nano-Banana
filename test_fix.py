#!/usr/bin/env python3
"""Quick test to verify the Pollinations.ai fix"""

import requests
import time

print("=" * 70)
print("Testing Pollinations.ai Fix")
print("=" * 70)
print()

# Wait a moment for server to start
print("Waiting for server to start...")
time.sleep(2)

# Test 1: Health check
print("\n[1] Health Check...")
try:
    response = requests.get("http://localhost:10000/health", timeout=5)
    if response.status_code == 200:
        print("    ✓ Server is running")
    else:
        print(f"    ✗ Unexpected status: {response.status_code}")
        exit(1)
except Exception as e:
    print(f"    ✗ Server not responding: {e}")
    print("\n    Please start the server first:")
    print("    python main.py")
    exit(1)

# Test 2: Generate image
print("\n[2] Generating Test Image...")
print("    Prompt: 'A beautiful sunset over mountains'")

try:
    response = requests.post(
        "http://localhost:10000/v1/image/generations",
        json={"prompt": "A beautiful sunset over mountains"},
        timeout=30
    )
    
    if response.status_code == 200:
        data = response.json()
        image_url = data['data'][0]['url']
        
        print(f"    ✓ Success!")
        print(f"\n    Image URL:")
        print(f"    {image_url}")
        print()
        
        # Check if it's a Pollinations URL
        if "pollinations.ai" in image_url:
            print("    ✓ Using Pollinations.ai (REAL AI images!)")
            print("    ✓ Fix is working correctly!")
        elif "picsum.photos" in image_url:
            print("    ✗ Still using fallback (random images)")
            print("    ✗ Fix may not be applied correctly")
        else:
            print(f"    ? Unknown provider: {image_url}")
        
        # Save URL to file
        with open("test_image_url.txt", "w") as f:
            f.write(image_url)
        print(f"\n    Image URL saved to: test_image_url.txt")
        print(f"    Open this URL in your browser to see the AI-generated image!")
        
    else:
        print(f"    ✗ Error: {response.status_code}")
        print(f"    Response: {response.text}")
        
except Exception as e:
    print(f"    ✗ Request failed: {e}")

print()
print("=" * 70)
print("Test Complete!")
print("=" * 70)
