# 🚀 Quick API Reference Card

## Setup (First Time)
```bash
python setup_api.py    # Interactive setup
python main.py         # Start server
```

## Server URLs
- **Local:** http://localhost:10000
- **Network:** http://YOUR_IP:10000
- **Web UI:** http://localhost:10000/web
- **API Docs:** http://localhost:10000/docs

## Environment Variables
```bash
export ADMIN_PASSWORD="your_password"
export NANO_BANANA_API_KEY="nb_your_key"
export HOST="0.0.0.0"
export PORT="10000"
```

## Admin Commands

### Generate API Key
```bash
curl -X POST "http://localhost:10000/v1/admin/api-keys/generate?name=MyKey" \
  -H "X-Admin-Password: your_password"
```

### List API Keys
```bash
curl -X GET "http://localhost:10000/v1/admin/api-keys/list" \
  -H "X-Admin-Password: your_password"
```

### Enable/Disable Auth
```bash
# Enable
curl -X POST "http://localhost:10000/v1/admin/api-keys/toggle?enabled=true" \
  -H "X-Admin-Password: your_password"

# Disable
curl -X POST "http://localhost:10000/v1/admin/api-keys/toggle?enabled=false" \
  -H "X-Admin-Password: your_password"
```

### Revoke API Key
```bash
curl -X DELETE "http://localhost:10000/v1/admin/api-keys/revoke?key_hash_prefix=abc123" \
  -H "X-Admin-Password: your_password"
```

## API Usage

### Generate Image (with API key)
```bash
curl -X POST "http://localhost:10000/v1/image/generations" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: nb_your_api_key" \
  -d '{
    "prompt": "A beautiful sunset over mountains",
    "format": "jpg",
    "resolution": "1024x1024",
    "quality": "high"
  }'
```

### Generate Image (without API key - if auth disabled)
```bash
curl -X POST "http://localhost:10000/v1/image/generations" \
  -H "Content-Type: application/json" \
  -d '{"prompt": "A cat in space"}'
```

### Python Example
```python
import requests

url = "http://localhost:10000/v1/image/generations"
headers = {
    "Content-Type": "application/json",
    "X-API-Key": "nb_your_api_key"
}
data = {"prompt": "A cute dog", "format": "jpg"}

response = requests.post(url, json=data, headers=headers)
print(response.json()['data'][0]['url'])
```

### JavaScript Example
```javascript
const response = await fetch('http://localhost:10000/v1/image/generations', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
    'X-API-Key': 'nb_your_api_key'
  },
  body: JSON.stringify({
    prompt: 'A cute dog',
    format: 'jpg'
  })
});

const result = await response.json();
console.log(result.data[0].url);
```

## Request Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `prompt` | string | required | Text description of image |
| `image_url` | string | optional | Starting image URL for editing |
| `format` | string | "jpg" | Output format (jpg, png, webp) |
| `resolution` | string | "1024x1024" | Image size |
| `quality` | string | "high" | Quality setting |
| `strength` | float | 0.8 | Modification strength (0.0-1.0) |
| `negative_prompt` | string | optional | What to avoid |
| `style` | string | optional | Style preset |
| `seed` | int | optional | For reproducible results |

## Response Format
```json
{
  "created": 1698765432,
  "task_id": "abc-123-def-456",
  "data": [
    {
      "url": "https://uguu.se/xxxxx.jpg",
      "revised_prompt": "Your prompt"
    }
  ]
}
```

## Other Endpoints

### Health Check
```bash
curl http://localhost:10000/health
```

### Get Statistics
```bash
curl http://localhost:10000/v1/stats
```

### Get Progress
```bash
curl http://localhost:10000/v1/progress/TASK_ID
```

### Get Gallery
```bash
curl http://localhost:10000/v1/gallery
```

## Common Issues

| Issue | Solution |
|-------|----------|
| "Invalid API key" | Check key is correct and auth is enabled |
| "API key required" | Add X-API-Key header or disable auth |
| Can't access from network | Use 0.0.0.0 as HOST, check firewall |
| Admin commands fail | Set ADMIN_PASSWORD environment variable |

## Files to Keep Secret
- ✅ `api_keys.json` - Contains hashed API keys
- ✅ `.env` - Contains admin password
- ✅ `YOUR_API_KEY.txt` - Contains your API key

## Quick Test
```bash
# Test without auth
curl -X POST "http://localhost:10000/v1/image/generations" \
  -H "Content-Type: application/json" \
  -d '{"prompt": "test image"}'

# Test with auth
curl -X POST "http://localhost:10000/v1/image/generations" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: nb_your_key" \
  -d '{"prompt": "test image"}'
```

## Need More Help?
- 📖 Full Guide: [API_SETUP_GUIDE.md](API_SETUP_GUIDE.md)
- 🔐 Auth Summary: [API_AUTHENTICATION_SUMMARY.md](API_AUTHENTICATION_SUMMARY.md)
- 💻 Example Client: [example_client.py](example_client.py)
- 📚 API Docs: http://localhost:10000/docs
