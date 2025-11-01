# Getting Started with Nano Banana API

## Quick Demo (Just Created!)

I've set up a demo configuration for you. Here's what was created:

### Generated Files
- ✅ `.env` - Contains admin password
- ✅ `api_keys.json` - Contains 2 demo API keys (hashed)
- ✅ `YOUR_API_KEYS_DEMO.txt` - Your API keys in plain text

### Your Demo Credentials

**Admin Password:** `demo_admin_password_123`

**API Keys:**
- **Demo-Key-1:** `nb_kTjhzSHtkGWIBtp-8a8qe3FUiyHQ9iisr3aZ9ZhUh4o`
- **Demo-Key-2:** `nb_Uqdet_U9z6f41iPmFmtEebHmJuUPGPQCXNtSdDSPHpY`

---

## Start Using the API (3 Simple Steps)

### Step 1: Start the Server
```bash
python main.py
```

The server will start on `http://0.0.0.0:10000` (accessible from any network interface).

You'll see output like:
```
================================================================================
Nano Banana Image Generation API Server
================================================================================
Server starting on: http://0.0.0.0:10000
Web interface: http://0.0.0.0:10000/web
API docs: http://0.0.0.0:10000/docs
API endpoint: POST http://0.0.0.0:10000/v1/image/generations

API Key Auth: DISABLED
================================================================================
```

### Step 2: Test Without Authentication (Default)

Since authentication is **disabled by default**, you can test immediately:

```bash
curl -X POST "http://localhost:10000/v1/image/generations" \
  -H "Content-Type: application/json" \
  -d '{"prompt": "A cute cat wearing sunglasses"}'
```

Or use Python:
```python
import requests

response = requests.post(
    "http://localhost:10000/v1/image/generations",
    json={"prompt": "A cute cat wearing sunglasses"}
)

print(response.json()['data'][0]['url'])
```

### Step 3: Enable Authentication (Optional)

When you're ready to secure your API:

```bash
curl -X POST "http://localhost:10000/v1/admin/api-keys/toggle?enabled=true" \
  -H "X-Admin-Password: demo_admin_password_123"
```

Now all requests require an API key:

```bash
curl -X POST "http://localhost:10000/v1/image/generations" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: nb_kTjhzSHtkGWIBtp-8a8qe3FUiyHQ9iisr3aZ9ZhUh4o" \
  -d '{"prompt": "A cute cat wearing sunglasses"}'
```

---

## Access Points

Once the server is running, you can access:

| URL | Description |
|-----|-------------|
| `http://localhost:10000` | API info page |
| `http://localhost:10000/web` | Web interface (v5 - AI Enhanced) |
| `http://localhost:10000/docs` | Interactive API documentation (Swagger) |
| `http://localhost:10000/health` | Health check endpoint |
| `http://localhost:10000/v1/image/generations` | Main generation endpoint |

---

## Network Access

### Local Network
Your server is accessible from other devices on your network:

1. Find your local IP:
   - Windows: `ipconfig` (look for IPv4 Address)
   - Linux/Mac: `ip addr` or `ifconfig`

2. Access from other devices:
   - `http://YOUR_LOCAL_IP:10000/web`
   - Example: `http://192.168.1.100:10000/web`

### Internet Access (Advanced)
To make your server accessible from the internet:

1. **Set up port forwarding** on your router (port 10000 → your computer's local IP)
2. **Find your public IP:** https://whatismyipaddress.com
3. **Enable API key authentication** (REQUIRED for security!)
4. **Access via:** `http://YOUR_PUBLIC_IP:10000`

⚠️ **Security Warning:** Never expose your server to the internet without enabling API key authentication!

---

## Using the Example Client

I've created a Python client for you:

```bash
# Set your API key (if auth is enabled)
export NANO_BANANA_API_KEY="nb_kTjhzSHtkGWIBtp-8a8qe3FUiyHQ9iisr3aZ9ZhUh4o"

# Run the example
python example_client.py
```

The client will:
1. Check API health
2. Generate a test image
3. Show statistics
4. Save the image URL to a file

---

## Managing API Keys

### List All Keys
```bash
curl -X GET "http://localhost:10000/v1/admin/api-keys/list" \
  -H "X-Admin-Password: demo_admin_password_123"
```

### Generate a New Key
```bash
curl -X POST "http://localhost:10000/v1/admin/api-keys/generate?name=MyNewKey" \
  -H "X-Admin-Password: demo_admin_password_123"
```

### Disable Authentication
```bash
curl -X POST "http://localhost:10000/v1/admin/api-keys/toggle?enabled=false" \
  -H "X-Admin-Password: demo_admin_password_123"
```

### Revoke a Key
```bash
# First, list keys to get the hash prefix
curl -X GET "http://localhost:10000/v1/admin/api-keys/list" \
  -H "X-Admin-Password: demo_admin_password_123"

# Then revoke using the hash prefix
curl -X DELETE "http://localhost:10000/v1/admin/api-keys/revoke?key_hash_prefix=abc123" \
  -H "X-Admin-Password: demo_admin_password_123"
```

---

## API Request Examples

### Basic Image Generation
```bash
curl -X POST "http://localhost:10000/v1/image/generations" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: YOUR_KEY_HERE" \
  -d '{
    "prompt": "A beautiful sunset over mountains"
  }'
```

### With All Options
```bash
curl -X POST "http://localhost:10000/v1/image/generations" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: YOUR_KEY_HERE" \
  -d '{
    "prompt": "A futuristic city at night",
    "format": "png",
    "resolution": "1024x1024",
    "quality": "high",
    "negative_prompt": "blurry, low quality",
    "style": "realistic"
  }'
```

### Image Editing (Starting from URL)
```bash
curl -X POST "http://localhost:10000/v1/image/generations" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: YOUR_KEY_HERE" \
  -d '{
    "prompt": "Add a rainbow in the sky",
    "image_url": "https://example.com/image.jpg",
    "strength": 0.7
  }'
```

---

## Response Format

Successful response:
```json
{
  "created": 1698765432,
  "task_id": "abc-123-def-456",
  "data": [
    {
      "url": "https://uguu.se/xxxxx.jpg",
      "revised_prompt": "A beautiful sunset over mountains"
    }
  ]
}
```

Error response (no API key when required):
```json
{
  "detail": "API key required. Include X-API-Key header with your request."
}
```

Error response (invalid API key):
```json
{
  "detail": "Invalid API key"
}
```

---

## Web Interface

Visit `http://localhost:10000/web` for the full-featured web interface with:
- Drag & drop image upload
- Real-time generation progress
- Image gallery
- Advanced controls
- Dark mode
- Mobile responsive design

Multiple versions available:
- `/web` - Latest (v5 - AI Enhanced)
- `/web/v4.1` - Ultimate+ with comparison slider
- `/web/v4` - Ultimate
- `/web/v3` - Pro
- `/web/v2` - Enhanced
- `/web/v1` - Original

---

## Troubleshooting

### Server won't start
- Check if port 10000 is already in use
- Try a different port: `export PORT=8000` then `python main.py`

### "Connection refused" from network
- Verify server is running on `0.0.0.0` (not `127.0.0.1`)
- Check firewall settings
- Ensure port 10000 is open

### API key not working
- Verify authentication is enabled
- Check the key is correct (case-sensitive)
- Ensure you're using the `X-API-Key` header

### Image generation fails
- Check internet connection
- Review server logs for errors
- Try the fallback mode if enabled

---

## Next Steps

1. **Read the full guide:** [API_SETUP_GUIDE.md](API_SETUP_GUIDE.md)
2. **Quick reference:** [QUICK_API_REFERENCE.md](QUICK_API_REFERENCE.md)
3. **Feature summary:** [API_AUTHENTICATION_SUMMARY.md](API_AUTHENTICATION_SUMMARY.md)
4. **Main README:** [README.md](README.md)

---

## Production Checklist

Before deploying to production:

- [ ] Change the admin password from demo password
- [ ] Generate new API keys (revoke demo keys)
- [ ] Enable API key authentication
- [ ] Set up HTTPS (use nginx + Let's Encrypt)
- [ ] Configure firewall rules
- [ ] Set up monitoring and logging
- [ ] Test from external network
- [ ] Document your API keys securely

---

## Support

If you encounter issues:
1. Check the server logs (console output)
2. Review the troubleshooting section above
3. Test with the `/health` endpoint
4. Try the web interface to isolate API issues
5. Check the interactive docs at `/docs`

---

**You're all set! Start the server and begin generating images!** 🎨
