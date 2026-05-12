# 🎙️ LiveKit Voice Agent

A real-time AI voice assistant built with **LiveKit**, **Python**, and **OpenAI**. Speak naturally and get instant spoken responses powered by GPT-4o Mini.

## 🧠 Architecture

```
Your Voice → Whisper STT → GPT-4o Mini LLM → OpenAI TTS → Speaker
                    ↕
             LiveKit Server (Docker)
                    ↕
           LiveKit Python Agent SDK
```

## ⚙️ Tech Stack

| Component | Technology |
|-----------|-----------|
| Voice Transport | LiveKit (`ws://localhost:7880`) |
| Speech-to-Text | OpenAI Whisper (`whisper-1`) |
| Language Model | OpenAI GPT-4o Mini |
| Text-to-Speech | OpenAI TTS (`alloy` voice) |
| Voice Activity Detection | Silero VAD |
| Frontend | HTML + LiveKit JS SDK |

## 🚀 Setup & Run

### 1. Clone the repo
```bash
git clone https://github.com/your-username/livekit-voice-agent.git
cd livekit-voice-agent
```

### 2. Create virtual environment
```bash
python -m venv venv
# Windows
.\venv\Scripts\Activate.ps1
# Mac/Linux
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure environment
```bash
cp .env.example .env
# Edit .env and add your OpenAI API key
```

### 5. Start LiveKit server (Docker)
```bash
docker run -d --name livekit-server \
  --restart unless-stopped \
  -p 7880:7880 -p 7881:7881 -p 7882:7882/udp \
  livekit/livekit-server:latest \
  --keys "devkey: supersecretkey1234567890abcdef12"
```

### 6. Start the voice agent
```bash
python agent.py dev
```

### 7. Generate a token
```bash
python generate_token.py
```

### 8. Open the frontend
```bash
python -m http.server 8080
# Go to http://localhost:8080
```
Paste the token and click **Connect & Start**.

Or use the [LiveKit Agents Playground](https://agents-playground.livekit.io) with:
- URL: `ws://localhost:7880`
- Token: *(from generate_token.py)*

## 📁 Project Structure

```
├── agent.py            # Main voice agent (STT + LLM + TTS pipeline)
├── generate_token.py   # LiveKit access token generator
├── index.html          # Web frontend UI
├── requirements.txt    # Python dependencies
├── .env.example        # Environment variable template
└── README.md           # This file
```

## 🔑 Environment Variables

| Variable | Description |
|----------|-------------|
| `LIVEKIT_URL` | LiveKit server WebSocket URL |
| `LIVEKIT_API_KEY` | LiveKit API key |
| `LIVEKIT_API_SECRET` | LiveKit API secret (min 32 chars) |
| `OPENAI_API_KEY` | OpenAI API key |

## 📝 License
MIT
