# 🔐 API Authentication Feature - Summary

## What Was Added

This update adds **secure API key authentication** to the Nano Banana Image Generation API, allowing you to safely expose your server to the internet or share access with others.

---

## 📋 New Features

### 1. **API Key Authentication System**
- ✅ Secure API key generation with `nb_` prefix
- ✅ SHA-256 hashing for secure storage
- ✅ Per-key usage tracking and timestamps
- ✅ Enable/disable authentication on-demand
- ✅ Multiple API keys support (different keys for different users/apps)

### 2. **Admin Management Endpoints**
- `POST /v1/admin/api-keys/generate` - Generate new API keys
- `GET /v1/admin/api-keys/list` - List all API keys (without revealing actual keys)
- `POST /v1/admin/api-keys/toggle` - Enable/disable API key authentication
- `DELETE /v1/admin/api-keys/revoke` - Revoke an API key

### 3. **Protected Endpoints**
- Main generation endpoint now supports optional API key authentication
- Authentication can be toggled without code changes
- Backward compatible (works without API keys when disabled)

### 4. **Setup Tools**
- `setup_api.py` - Interactive setup wizard
- `example_client.py` - Example Python client with API key support
- `API_SETUP_GUIDE.md` - Comprehensive documentation

---

## 🗂️ New Files Created

| File | Purpose |
|------|---------|
| `API_SETUP_GUIDE.md` | Complete guide for setting up and using the API |
| `setup_api.py` | Interactive setup wizard for API keys |
| `example_client.py` | Example Python client demonstrating API usage |
| `API_AUTHENTICATION_SUMMARY.md` | This file - summary of changes |
| `api_keys.json` | Storage for API keys (auto-generated, gitignored) |
| `.env` | Environment variables for admin password (gitignored) |

---

## 🔧 Modified Files

### `main.py`
**Added:**
- API key authentication system (lines 26-82)
- API key verification dependency for protected endpoints
- Admin management endpoints (lines 1070-1166)
- Enhanced server startup with configuration display
- Support for `0.0.0.0` binding (external access)
- Environment variable support for HOST and PORT

**Changes:**
- Added `verify_api_key` dependency to `/v1/image/generations` endpoint
- Server now binds to `0.0.0.0` by default (was `127.0.0.1`)
- Enhanced logging on startup showing API key status

### `README.md`
**Added:**
- Option 3: API Server with Authentication
- API Key Authentication section
- Link to API_SETUP_GUIDE.md

### `.gitignore`
**Added entries:**
- `api_keys.json`
- `YOUR_API_KEY.txt`
- `.env`
- `generated_image_url.txt`

---

## 🚀 How to Use

### Quick Start (3 Steps)

1. **Run the setup wizard:**
   ```bash
   python setup_api.py
   ```

2. **Start the server:**
   ```bash
   python main.py
   ```

3. **Use your API key:**
   ```bash
   curl -X POST "http://localhost:10000/v1/image/generations" \
     -H "Content-Type: application/json" \
     -H "X-API-Key: nb_your_api_key_here" \
     -d '{"prompt": "A cat in space"}'
   ```

### Manual Setup

1. **Set admin password:**
   ```bash
   export ADMIN_PASSWORD="your_secure_password"
   ```

2. **Generate API key:**
   ```bash
   curl -X POST "http://localhost:10000/v1/admin/api-keys/generate?name=MyKey" \
     -H "X-Admin-Password: your_secure_password"
   ```

3. **Enable authentication:**
   ```bash
   curl -X POST "http://localhost:10000/v1/admin/api-keys/toggle?enabled=true" \
     -H "X-Admin-Password: your_secure_password"
   ```

---

## 🔒 Security Features

### 1. **Secure Key Storage**
- API keys are hashed with SHA-256 before storage
- Original keys are never stored
- Keys are only shown once during generation

### 2. **Admin Password Protection**
- All admin endpoints require password authentication
- Password stored in environment variable (not in code)
- Separate from API keys for better security

### 3. **Optional Authentication**
- Can be enabled/disabled without code changes
- Useful for development vs. production
- Backward compatible with existing code

### 4. **Usage Tracking**
- Track when each key was last used
- Monitor usage patterns
- Identify unused keys for cleanup

---

## 📊 API Key Management

### Generate a Key
```bash
curl -X POST "http://localhost:10000/v1/admin/api-keys/generate?name=ProductionKey" \
  -H "X-Admin-Password: your_password"
```

**Response:**
```json
{
  "success": true,
  "api_key": "nb_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
  "name": "ProductionKey",
  "message": "Save this API key securely. It won't be shown again!"
}
```

### List All Keys
```bash
curl -X GET "http://localhost:10000/v1/admin/api-keys/list" \
  -H "X-Admin-Password: your_password"
```

**Response:**
```json
{
  "enabled": true,
  "total_keys": 2,
  "keys": [
    {
      "name": "ProductionKey",
      "created": 1698765432,
      "last_used": 1698765500,
      "usage_count": 0,
      "key_hash": "abc123def456..."
    }
  ]
}
```

### Revoke a Key
```bash
curl -X DELETE "http://localhost:10000/v1/admin/api-keys/revoke?key_hash_prefix=abc123" \
  -H "X-Admin-Password: your_password"
```

---

## 🌐 Deployment Scenarios

### Scenario 1: Local Development
- **Auth:** Disabled
- **Access:** localhost only
- **Use case:** Testing and development

### Scenario 2: Local Network Server
- **Auth:** Optional
- **Access:** Local network (192.168.x.x)
- **Use case:** Home/office use

### Scenario 3: Internet-Facing Server
- **Auth:** **REQUIRED** ✅
- **Access:** Public internet
- **Use case:** Production API, sharing with others

### Scenario 4: Cloud Deployment
- **Auth:** **REQUIRED** ✅
- **Access:** Cloud provider (Render, Railway, Heroku, etc.)
- **Use case:** Production service

---

## 🔄 Migration Guide

### If You're Already Using the API

**Good news:** No changes required! The API is backward compatible.

**To enable authentication:**
1. Run `python setup_api.py`
2. Enable authentication when prompted
3. Update your client code to include the API key header

**Example update:**
```python
# Before
response = requests.post(url, json=data)

# After
headers = {"X-API-Key": "nb_your_key_here"}
response = requests.post(url, json=data, headers=headers)
```

---

## 📝 Configuration Files

### `api_keys.json` (auto-generated)
```json
{
  "enabled": true,
  "keys": {
    "hashed_key_1": {
      "name": "Production",
      "created": 1698765432,
      "last_used": 1698765500,
      "usage_count": 0
    }
  }
}
```

### `.env` (created by setup_api.py)
```
ADMIN_PASSWORD=your_secure_password
HOST=0.0.0.0
PORT=10000
```

---

## 🆘 Troubleshooting

### "Invalid API key" Error
- ✅ Check that authentication is enabled
- ✅ Verify the API key is correct (case-sensitive)
- ✅ Ensure you're using the `X-API-Key` header

### "API key required" Error
- ✅ Authentication is enabled but no key was provided
- ✅ Add the `X-API-Key` header to your request

### Can't Access Admin Endpoints
- ✅ Check that `ADMIN_PASSWORD` environment variable is set
- ✅ Verify you're using the `X-Admin-Password` header
- ✅ Ensure the password matches

### Server Not Accessible from Network
- ✅ Check that server is running on `0.0.0.0` (not `127.0.0.1`)
- ✅ Verify firewall settings
- ✅ Check router port forwarding (if accessing from internet)

---

## 🎯 Best Practices

1. **Always use strong admin passwords**
   - Minimum 12 characters
   - Mix of letters, numbers, symbols
   - Use a password manager

2. **Enable authentication for production**
   - Never expose an unauthenticated API to the internet
   - Use different keys for different environments

3. **Rotate keys regularly**
   - Generate new keys periodically
   - Revoke old/unused keys
   - Monitor usage patterns

4. **Use HTTPS in production**
   - Set up a reverse proxy (nginx)
   - Use Let's Encrypt for SSL certificates
   - Never send API keys over HTTP

5. **Monitor and log**
   - Check server logs regularly
   - Review API key usage
   - Set up alerts for suspicious activity

---

## 📚 Additional Resources

- **Full Setup Guide:** [API_SETUP_GUIDE.md](API_SETUP_GUIDE.md)
- **Example Client:** [example_client.py](example_client.py)
- **API Documentation:** http://localhost:10000/docs (when server is running)
- **Main README:** [README.md](README.md)

---

## 🎉 Summary

You now have a **production-ready API** with:
- ✅ Secure API key authentication
- ✅ Admin management interface
- ✅ Remote access capability
- ✅ Usage tracking
- ✅ Easy setup and management
- ✅ Comprehensive documentation

**Ready to share your image generation API with the world! 🍌**
