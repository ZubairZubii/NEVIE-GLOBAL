# NEVIE-GLOBAL™ API

FastAPI-based AI summarization and recommendation service integrated with Groq AI and n8n workflows.
<img width="1536" height="898" alt="image" src="https://github.com/user-attachments/assets/0518b5f4-e6bf-4258-a523-c405689b4e15" />
<img width="1774" height="741" alt="image" src="https://github.com/user-attachments/assets/0ef3e110-e731-4aa7-9412-5bf5385de59d" />

##  Quick Start

### Installation

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Run Server

```bash
uvicorn main:app --reload
```

Server runs on: `http://127.0.0.1:8000`

### With ngrok (for n8n integration)

```bash
ngrok http 8000
```

**ngrok URL**: `https://ffbfe48a1619.ngrok-free.app` → `http://localhost:8000`

---

## 📡 API Endpoints

### 1. POST `/nevie/test`

**Purpose**: Summarize a message using Groq AI

**Request**:
```json
{
  "message": "Hello"
}
```

**Response**:
```json
{
  "status": "ok",
  "summary": "A greeting message.",
  "timestamp": "2025-12-12T16:22:20.049380"
}
```

**Features**:
-  Input validation
-  Groq AI integration
-  JSON logging
-  Error handling

---

### 2. POST `/nevie/recommendation`

**Purpose**: Generate AI-powered recommendation from summary

**Request**:
```json
{
  "summary": "A greeting message."
}
```

**Response**:
```json
{
  "status": "ok",
  "recommendation": "Consider responding to the greeting...",
  "timestamp": "2025-12-12T16:22:55.869771"
}
```

---


##  Important Configuration

### Groq API Key Setup

1. Copy the example environment file:
```bash
cp .env.example .env
```

2. Edit `.env` and add your Groq API key:
```
GROQ_API_KEY=your-actual-groq-api-key-here
```

3. Get your API key from: https://console.groq.com/

**Important**: Never commit your `.env` file to Git. It's already in `.gitignore`.

### ngrok Setup

1. Install ngrok: https://ngrok.com/download
2. Start ngrok: `ngrok http 8000`
3. Use the provided HTTPS URL in n8n workflow

### n8n Webhook

**Webhook URL**: `https://zubiidev.app.n8n.cloud/webhook-test/nevie-test`

**n8n Workflow Steps**:
1. **Webhook Trigger** - Receives POST requests
2. **HTTP Request #1** - Calls `/nevie/test` endpoint
3. **HTTP Request #2** - Calls `/nevie/recommendation` endpoint
4. **Respond Node** - Returns combined result

---

##  Testing

### Test API Directly

```bash
# Test summarization
curl -X POST "http://127.0.0.1:8000/nevie/test" \
  -H "Content-Type: application/json" \
  -d '{"message":"Hello world"}'

# Test recommendation
curl -X POST "http://127.0.0.1:8000/nevie/recommendation" \
  -H "Content-Type: application/json" \
  -d '{"summary":"A greeting message."}'
```

### Test via ngrok

```bash
# Test summarization
curl -X POST "https://ffbfe48a1619.ngrok-free.app/nevie/test" \
  -H "Content-Type: application/json" \
  -d '{"message":"Hello world"}'
```

