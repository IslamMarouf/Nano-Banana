# 🔑 API Setup Guide - Nano Banana Image Generator

This guide will help you set up your Nano Banana server with API key authentication so anyone can access it remotely.

## 📋 Table of Contents
1. [Quick Start](#quick-start)
2. [Setting Up the Server](#setting-up-the-server)
3. [API Key Management](#api-key-management)
4. [Using the API](#using-the-api)
5. [Deployment Options](#deployment-options)
6. [Security Best Practices](#security-best-practices)

---

## 🚀 Quick Start

### 1. Start the Server
```bash
python main.py
```

By default, the server runs on `http://0.0.0.0:10000` (accessible from any network interface).

### 2. Set Admin Password (IMPORTANT!)
Set an admin password as an environment variable:

**Windows (PowerShell):**
```powershell
$env:ADMIN_PASSWORD="your_secure_password_here"
python main.py
```

**Linux/Mac:**
```bash
export ADMIN_PASSWORD="your_secure_password_here"
python main.py
```

**Or create a `.env` file:**
```
ADMIN_PASSWORD=your_secure_password_here
HOST=0.0.0.0
PORT=10000
```

---

## 🌐 Setting Up the Server

### Local Network Access
Your server is now accessible at:
- **Local:** `http://localhost:10000`
- **Network:** `http://YOUR_LOCAL_IP:10000`

To find your local IP:
- **Windows:** `ipconfig` (look for IPv4 Address)
- **Linux/Mac:** `ifconfig` or `ip addr`

### Internet Access (Port Forwarding)
To make your server accessible from the internet:

1. **Configure your router** to forward port 10000 to your computer's local IP
2. **Find your public IP:** Visit https://whatismyipaddress.com
3. **Access via:** `http://YOUR_PUBLIC_IP:10000`

**⚠️ Security Warning:** Only do this if you enable API key authentication!

---

## 🔑 API Key Management

### Enable API Key Authentication

**Step 1: Generate an API Key**
```bash
curl -X POST "http://localhost:10000/v1/admin/api-keys/generate?name=MyFirstKey" \
  -H "X-Admin-Password: your_secure_password_here"
```

**Response:**
```json
{
  "success": true,
  "api_key": "nb_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
  "name": "MyFirstKey",
  "message": "Save this API key securely. It won't be shown again!",
  "usage": "Include this key in the X-API-Key header for all requests"
}
```

**⚠️ IMPORTANT:** Save the `api_key` value immediately! It won't be shown again.

**Step 2: Enable API Key Authentication**
```bash
curl -X POST "http://localhost:10000/v1/admin/api-keys/toggle?enabled=true" \
  -H "X-Admin-Password: your_secure_password_here"
```

### List All API Keys
```bash
curl -X GET "http://localhost:10000/v1/admin/api-keys/list" \
  -H "X-Admin-Password: your_secure_password_here"
```

### Revoke an API Key
```bash
curl -X DELETE "http://localhost:10000/v1/admin/api-keys/revoke?key_hash_prefix=abc123" \
  -H "X-Admin-Password: your_secure_password_here"
```

---

## 🎨 Using the API

### Base URL
```
http://YOUR_SERVER_IP:10000
```

### Endpoints

#### 1. Generate Image (Main Endpoint)
**Endpoint:** `POST /v1/image/generations`

**Headers:**
- `Content-Type: application/json`
- `X-API-Key: your_api_key_here` (if authentication is enabled)

**Request Body:**
```json
{
  "prompt": "A beautiful sunset over mountains",
  "format": "jpg",
  "resolution": "1024x1024",
  "quality": "high"
}
```

**Example with cURL:**
```bash
curl -X POST "http://localhost:10000/v1/image/generations" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: nb_your_api_key_here" \
  -d '{
    "prompt": "A beautiful sunset over mountains",
    "format": "jpg",
    "resolution": "1024x1024"
  }'
```

**Example with Python:**
```python
import requests

url = "http://localhost:10000/v1/image/generations"
headers = {
    "Content-Type": "application/json",
    "X-API-Key": "nb_your_api_key_here"
}
data = {
    "prompt": "A beautiful sunset over mountains",
    "format": "jpg",
    "resolution": "1024x1024"
}

response = requests.post(url, json=data, headers=headers)
result = response.json()
print(f"Image URL: {result['data'][0]['url']}")
```

**Example with JavaScript:**
```javascript
const response = await fetch('http://localhost:10000/v1/image/generations', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
    'X-API-Key': 'nb_your_api_key_here'
  },
  body: JSON.stringify({
    prompt: 'A beautiful sunset over mountains',
    format: 'jpg',
    resolution: '1024x1024'
  })
});

const result = await response.json();
console.log('Image URL:', result.data[0].url);
```

**Response:**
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

#### 2. Health Check
**Endpoint:** `GET /health`

```bash
curl http://localhost:10000/health
```

#### 3. API Documentation
Visit `http://localhost:10000/docs` for interactive API documentation (Swagger UI).

#### 4. Web Interface
Visit `http://localhost:10000/web` for the browser-based interface.

---

## 🚀 Deployment Options

### Option 1: Local Network Server
Perfect for home/office use:
- Run on your local machine
- Access from devices on the same network
- No internet exposure

### Option 2: Cloud Deployment

#### Deploy to Render.com (Free Tier)
1. Push your code to GitHub
2. Create a new Web Service on Render
3. Set environment variables:
   - `ADMIN_PASSWORD=your_password`
4. Deploy!

#### Deploy to Railway.app
1. Connect your GitHub repo
2. Set environment variables
3. Deploy automatically

#### Deploy to Heroku
```bash
# Create Procfile
echo "web: uvicorn main:app --host 0.0.0.0 --port \$PORT" > Procfile

# Deploy
heroku create your-app-name
git push heroku main
```

### Option 3: VPS/Dedicated Server
Deploy on DigitalOcean, AWS, Azure, etc.

**Using systemd (Linux):**
Create `/etc/systemd/system/nano-banana.service`:
```ini
[Unit]
Description=Nano Banana Image API
After=network.target

[Service]
Type=simple
User=your_user
WorkingDirectory=/path/to/Nano-Banana
Environment="ADMIN_PASSWORD=your_password"
ExecStart=/usr/bin/python3 main.py
Restart=always

[Install]
WantedBy=multi-user.target
```

Enable and start:
```bash
sudo systemctl enable nano-banana
sudo systemctl start nano-banana
```

---

## 🔒 Security Best Practices

### 1. Always Use Strong Admin Password
```bash
# Generate a strong password
openssl rand -base64 32
```

### 2. Enable API Key Authentication
Never expose your server to the internet without API key authentication enabled!

### 3. Use HTTPS in Production
Set up a reverse proxy with SSL (nginx + Let's Encrypt):

**nginx config:**
```nginx
server {
    listen 80;
    server_name your-domain.com;
    
    location / {
        proxy_pass http://localhost:10000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### 4. Rate Limiting
Consider adding rate limiting to prevent abuse:
```python
# Install: pip install slowapi
from slowapi import Limiter
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter

@app.post("/v1/image/generations")
@limiter.limit("10/minute")
async def create_image(...):
    ...
```

### 5. Monitor API Usage
Check your API key usage regularly:
```bash
curl -X GET "http://localhost:10000/v1/admin/api-keys/list" \
  -H "X-Admin-Password: your_password"
```

### 6. Firewall Configuration
Only open necessary ports:
```bash
# Ubuntu/Debian
sudo ufw allow 10000/tcp
sudo ufw enable
```

---

## 📊 Monitoring & Logs

### View Server Logs
The server logs all requests with timestamps and color coding.

### Check Statistics
```bash
curl http://localhost:10000/v1/stats
```

### Check Generation Progress
```bash
curl http://localhost:10000/v1/progress/TASK_ID
```

---

## 🆘 Troubleshooting

### Server Not Accessible from Network
1. Check firewall settings
2. Verify server is running on `0.0.0.0` not `127.0.0.1`
3. Check router port forwarding

### API Key Not Working
1. Verify authentication is enabled
2. Check the API key is correct (case-sensitive)
3. Ensure `X-API-Key` header is included

### Generation Fails
1. Check server logs
2. Verify internet connection
3. Check VisualGPT.io service status

---

## 📞 Support

For issues or questions:
1. Check the logs
2. Review the API documentation at `/docs`
3. Test with the web interface at `/web`

---

## 🎉 Quick Reference Card

```bash
# Start server
python main.py

# Generate API key
curl -X POST "http://localhost:10000/v1/admin/api-keys/generate?name=MyKey" \
  -H "X-Admin-Password: your_password"

# Enable auth
curl -X POST "http://localhost:10000/v1/admin/api-keys/toggle?enabled=true" \
  -H "X-Admin-Password: your_password"

# Generate image
curl -X POST "http://localhost:10000/v1/image/generations" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your_api_key" \
  -d '{"prompt": "A cat in space"}'
```

---

**Happy generating! 🍌**
