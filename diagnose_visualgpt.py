#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Diagnostic script to test VisualGPT.io API directly
This helps identify what's wrong with the image generation
"""

import requests
import json
import time
import random
import string
import sys

# Fix Windows console encoding
if sys.platform == 'win32':
    import codecs
    sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')
    sys.stderr = codecs.getwriter('utf-8')(sys.stderr.buffer, 'strict')

def generate_cookie():
    """Generate a random cookie string"""
    random_str = ''.join(random.choices(string.ascii_letters + string.digits, k=32))
    return f"_ga=GA1.1.{random.randint(100000000, 999999999)}.{int(time.time())}; " \
           f"_ga_XXXXXXXXXX=GS1.1.{int(time.time())}.1.1.{int(time.time())}.0.0.0; " \
           f"session_id={random_str}"

def test_visualgpt_api():
    """Test the VisualGPT.io API"""
    
    print("=" * 70)
    print("VisualGPT.io API Diagnostic Tool")
    print("=" * 70)
    print()
    
    # Step 1: Check if VisualGPT.io is accessible
    print("[1] Testing VisualGPT.io accessibility...")
    try:
        response = requests.get("https://visualgpt.io", timeout=10)
        print(f"    Status: {response.status_code}")
        if response.status_code == 200:
            print("    [OK] VisualGPT.io is accessible")
        else:
            print(f"    [WARN] Unexpected status code: {response.status_code}")
    except Exception as e:
        print(f"    [ERROR] Cannot reach VisualGPT.io: {e}")
        return
    
    print()
    
    # Step 2: Test the API endpoint
    print("[2] Testing API endpoint...")
    
    url = "https://visualgpt.io/api/v1/prediction/handle"
    
    # Prepare headers
    cookie_string = generate_cookie()
    headers = {
        "authority": "visualgpt.io",
        "method": "POST",
        "path": "/api/v1/prediction/handle",
        "scheme": "https",
        "accept": "application/json, text/plain, */*",
        "accept-encoding": "gzip, deflate",
        "accept-language": "en-US,en;q=0.9",
        "content-type": "application/json; charset=UTF-8",
        "cookie": cookie_string,
        "origin": "https://visualgpt.io",
        "referer": "https://visualgpt.io/ai-models/nano-banana",
        "sec-ch-ua": '"Chromium";v="131", "Not_A Brand";v="24"',
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": '"Windows"',
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
        "x-requested-with": "XMLHttpRequest"
    }
    
    # Prepare payload
    payload = {
        "image_urls": ["https://wallpaperaccess.com/full/1556608.jpg"],
        "type": 61,
        "user_prompt": "A cute cat wearing sunglasses",
        "sub_type": 2,
        "aspect_ratio": "",
        "num": ""
    }
    
    print(f"    URL: {url}")
    print(f"    Payload: {json.dumps(payload, indent=6)}")
    print()
    
    try:
        print("    Sending request...")
        response = requests.post(url, json=payload, headers=headers, timeout=30)
        
        print(f"    Response Status: {response.status_code}")
        print(f"    Response Headers: {dict(response.headers)}")
        print()
        
        if response.status_code == 200:
            print("    [OK] Request successful (200 OK)")
        else:
            print(f"    [WARN] Non-200 status: {response.status_code}")
        
        # Try to parse JSON
        try:
            data = response.json()
            print()
            print("    Response JSON:")
            print("    " + "=" * 66)
            print(json.dumps(data, indent=4))
            print("    " + "=" * 66)
            print()
            
            # Analyze the response
            code = data.get("code")
            message = data.get("message", "")
            response_data = data.get("data", {})
            
            print("[3] Response Analysis:")
            print(f"    Code: {code}")
            print(f"    Message: {message}")
            print(f"    Data keys: {list(response_data.keys())}")
            print()
            
            if code == 100000:
                print("    [OK] Success code (100000)")
                
                if "session_id" in response_data:
                    session_id = response_data["session_id"]
                    print(f"    [OK] Session ID found: {session_id}")
                    print()
                    print("    The API is working correctly!")
                else:
                    print("    [ERROR] No session_id in response!")
                    print("    This is the problem - API returns success but no session_id")
                    print()
                    print("    Possible reasons:")
                    print("    - VisualGPT.io changed their API response format")
                    print("    - Service requires authentication/payment now")
                    print("    - Rate limiting or quota exceeded")
                    print("    - Service is in maintenance mode")
            else:
                print(f"    [ERROR] Error code: {code}")
                print(f"    Message: {message}")
                
        except ValueError as e:
            print(f"    [ERROR] Invalid JSON response: {e}")
            print(f"    Raw response: {response.text[:500]}")
            
    except requests.exceptions.Timeout:
        print("    [ERROR] Request timed out")
    except requests.exceptions.RequestException as e:
        print(f"    [ERROR] Request failed: {e}")
    except Exception as e:
        print(f"    [ERROR] Unexpected error: {e}")
    
    print()
    print("=" * 70)
    print("Diagnostic complete!")
    print("=" * 70)

if __name__ == "__main__":
    test_visualgpt_api()
