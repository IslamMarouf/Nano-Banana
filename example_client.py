#!/usr/bin/env python3
"""
Example client for Nano Banana Image Generation API

This script demonstrates how to use the API to generate images.
"""

import requests
import json
import sys
import time
from typing import Optional

class NanoBananaClient:
    """Client for interacting with Nano Banana API"""
    
    def __init__(self, base_url: str, api_key: Optional[str] = None):
        """
        Initialize the client
        
        Args:
            base_url: Base URL of the API (e.g., "http://localhost:10000")
            api_key: Optional API key for authentication
        """
        self.base_url = base_url.rstrip('/')
        self.api_key = api_key
        self.session = requests.Session()
        
        # Set default headers
        self.session.headers.update({
            'Content-Type': 'application/json'
        })
        
        if self.api_key:
            self.session.headers.update({
                'X-API-Key': self.api_key
            })
    
    def health_check(self) -> dict:
        """Check if the API is healthy"""
        response = self.session.get(f"{self.base_url}/health")
        response.raise_for_status()
        return response.json()
    
    def generate_image(
        self,
        prompt: str,
        image_url: Optional[str] = None,
        format: str = "jpg",
        resolution: str = "1024x1024",
        quality: str = "high"
    ) -> dict:
        """
        Generate an image from a text prompt
        
        Args:
            prompt: Text description of the image
            image_url: Optional starting image URL for editing
            format: Output format (jpg, png, webp)
            resolution: Image resolution (512x512, 1024x1024, 2048x2048)
            quality: Quality setting (low, medium, high)
            
        Returns:
            dict: Response containing the generated image URL
        """
        data = {
            "prompt": prompt,
            "format": format,
            "resolution": resolution,
            "quality": quality
        }
        
        if image_url:
            data["image_url"] = image_url
        
        response = self.session.post(
            f"{self.base_url}/v1/image/generations",
            json=data
        )
        response.raise_for_status()
        return response.json()
    
    def get_progress(self, task_id: str) -> dict:
        """Get generation progress for a task"""
        response = self.session.get(f"{self.base_url}/v1/progress/{task_id}")
        response.raise_for_status()
        return response.json()
    
    def get_stats(self) -> dict:
        """Get API statistics"""
        response = self.session.get(f"{self.base_url}/v1/stats")
        response.raise_for_status()
        return response.json()


def main():
    """Example usage of the Nano Banana API client"""
    
    # Configuration
    BASE_URL = "http://localhost:10000"  # Change this to your server URL
    API_KEY = None  # Set this if API key authentication is enabled
    
    # You can also read from environment variables
    import os
    BASE_URL = os.getenv("NANO_BANANA_URL", BASE_URL)
    API_KEY = os.getenv("NANO_BANANA_API_KEY", API_KEY)
    
    # Create client
    print("🍌 Nano Banana API Client Example\n")
    client = NanoBananaClient(BASE_URL, API_KEY)
    
    # 1. Health check
    print("1️⃣ Checking API health...")
    try:
        health = client.health_check()
        print(f"   ✅ Status: {health['status']}")
        print(f"   📝 Service: {health['service']}\n")
    except Exception as e:
        print(f"   ❌ Error: {e}")
        print("   Make sure the server is running!\n")
        sys.exit(1)
    
    # 2. Generate an image
    print("2️⃣ Generating an image...")
    prompt = "A cute cat wearing sunglasses on a beach at sunset"
    print(f"   📝 Prompt: {prompt}")
    
    try:
        result = client.generate_image(
            prompt=prompt,
            format="jpg",
            resolution="1024x1024",
            quality="high"
        )
        
        print(f"   ✅ Success!")
        print(f"   🆔 Task ID: {result['task_id']}")
        print(f"   🖼️  Image URL: {result['data'][0]['url']}")
        print(f"   📅 Created: {time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(result['created']))}\n")
        
        # Save the URL to a file
        with open("generated_image_url.txt", "w") as f:
            f.write(result['data'][0]['url'])
        print("   💾 Image URL saved to: generated_image_url.txt\n")
        
    except requests.exceptions.HTTPError as e:
        if e.response.status_code == 401:
            print("   ❌ Authentication required! Set your API key.")
        elif e.response.status_code == 403:
            print("   ❌ Invalid API key!")
        else:
            print(f"   ❌ Error: {e}")
        print(f"   Response: {e.response.text}\n")
        sys.exit(1)
    except Exception as e:
        print(f"   ❌ Error: {e}\n")
        sys.exit(1)
    
    # 3. Get statistics
    print("3️⃣ Getting API statistics...")
    try:
        stats = client.get_stats()
        print(f"   📊 Total Generations: {stats.get('total_generations', 0)}")
        print(f"   ✅ Successful: {stats.get('successful_generations', 0)}")
        print(f"   ❌ Failed: {stats.get('failed_generations', 0)}")
        print(f"   🕐 Last Updated: {stats.get('last_updated', 'N/A')}\n")
    except Exception as e:
        print(f"   ⚠️  Could not fetch stats: {e}\n")
    
    print("✨ Done! Check the generated image URL above.")


if __name__ == "__main__":
    main()
