import requests
import json
import time
import random
import string

def generate_cookie():
    random_str = ''.join(random.choices(string.ascii_letters + string.digits, k=32))
    return f"_ga=GA1.1.{random.randint(100000000, 999999999)}.{int(time.time())}; session_id={random_str}"

url = "https://visualgpt.io/api/v1/prediction/handle"

headers = {
    "accept": "application/json, text/plain, */*",
    "content-type": "application/json; charset=UTF-8",
    "cookie": generate_cookie(),
    "origin": "https://visualgpt.io",
    "referer": "https://visualgpt.io/ai-models/nano-banana",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}

payload = {
    "image_urls": ["https://wallpaperaccess.com/full/1556608.jpg"],
    "type": 61,
    "user_prompt": "A cute cat",
    "sub_type": 2,
    "aspect_ratio": "",
    "num": ""
}

print("Testing VisualGPT.io API...")
print("URL:", url)

try:
    response = requests.post(url, json=payload, headers=headers, timeout=30)
    print("\nStatus Code:", response.status_code)
    
    data = response.json()
    
    # Write to file
    with open("api_response.json", "w") as f:
        json.dump(data, f, indent=2)
    
    print("\nResponse saved to: api_response.json")
    print("\nResponse summary:")
    print("  Code:", data.get("code"))
    print("  Message:", data.get("message"))
    print("  Data keys:", list(data.get("data", {}).keys()))
    
    if data.get("code") == 100000:
        if "session_id" in data.get("data", {}):
            print("\n[SUCCESS] Got session_id:", data["data"]["session_id"])
        else:
            print("\n[PROBLEM] Code is 100000 but NO session_id!")
            print("Full data:", data.get("data"))
    else:
        print("\n[ERROR] Non-success code")
        
except Exception as e:
    print("\n[ERROR]", str(e))
