# Kryptix AI — Context-Aware Chatbot

A Flask chatbot powered by Google's Gemini API. It demonstrates real LLM API integration, multi-turn conversation memory, context-window truncation, a custom system instruction, and user-friendly error handling.

## Features

- Google Gemini API integration using the official `google-genai` Python SDK.
- Separate conversation histories using a conversation ID.
- Context management: sends only the most recent 10 messages (configurable).
- Custom system instruction defining Kryptix AI's role and response style.
- API timeout and friendly error responses.
- API key loaded from `.env`; `.env` is ignored by Git.
- Responsive HTML/CSS/JavaScript interface.

## 1. Requirements

- Python 3.10 or newer
- A Google AI Studio API key
- Internet connection

## 2. Setup

### Windows PowerShell

```powershell
cd kryptix-ai-chatbot
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Open `.env` and replace the placeholder with your own key:

```env
GEMINI_API_KEY=your_actual_key_here
GEMINI_MODEL=gemini-3.5-flash-lite
MAX_HISTORY_MESSAGES=10
PORT=5000
```

Get a key from [Google AI Studio](https://aistudio.google.com/apikey). Never paste your key into source code, screenshots, GitHub, or this README.

### macOS / Linux

```bash
cd kryptix-ai-chatbot
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
```

Then edit `.env` and add your API key.

## 3. Run locally

```bash
python app.py
```

Open http://127.0.0.1:5000 in your browser.

Health check: http://127.0.0.1:5000/api/health

## 4. Test the required five-turn memory

Use one conversation and ask these messages in order:

1. "My name is Anas."
2. "I am learning Python and AI."
3. "I want to build an AI chatbot project."
4. "What programming language am I learning?"
5. "What is my name, and what project do I want to build?"

The last answer should correctly refer to information from earlier turns. Also test a second new conversation and confirm it does not inherit the first conversation's history.

## 5. Context management

`MAX_HISTORY_MESSAGES` controls how many recent messages are sent to Gemini. The default is 10 messages (user and model messages combined). Older messages are omitted from the next API request and the server-side history is bounded to the same size.

This is a simple truncation strategy. For a production service, consider token-based limits, a database-backed conversation store, authentication, rate limiting, and a summarization strategy.

## 6. API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Chat interface |
| GET | `/api/health` | Backend/API configuration status |
| POST | `/api/chat` | Send a message and receive an AI response |
| POST | `/api/reset` | Clear a conversation |

Example request:

```json
{
  "conversation_id": "demo-conversation-1",
  "message": "Remember that my favorite language is Python."
}
```

## 7. GitHub submission

Create a **public** GitHub repository named `kryptix-ai-chatbot`.

Before pushing, check that `.env` is not staged:

```bash
git status
```

Then:

```bash
git init
git add .
git status
git commit -m "Build Kryptix AI context-aware chatbot"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/kryptix-ai-chatbot.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username. Do not upload `.env`, API keys, or secret screenshots.

## 8. Deploy on Render

This project is a Flask/Python application, so it cannot be deployed as a normal
static Netlify site. The included `render.yaml` configures Render to build and
run the complete app, including its `/api` endpoints.

1. Push the `kryptix-ai-chatbot` project folder to a GitHub repository. Do not
   commit `.env`; it is ignored by Git.
2. In Render, choose **New → Blueprint** and connect that repository.
3. When prompted, provide `GEMINI_API_KEY` as a secret environment variable.
   The model and history settings are configured by `render.yaml`.
4. Wait for the deploy to finish, then open the generated `onrender.com` URL.
   Check `/api/health` on that URL; `api_configured` should be `true`.

If configuring a Web Service manually instead, use `pip install -r requirements.txt`
as the build command and `gunicorn app:app --bind 0.0.0.0:$PORT` as the start
command. Add `GEMINI_API_KEY` in the service's environment settings.

Netlify's 404 in this project can also happen if it publishes the outer folder:
the actual app is inside `kryptix-ai-chatbot`. However, pointing Netlify at that
folder alone will not make the Flask backend run; use Render for the full app.

The included in-memory history is intended for a single-process demonstration.
Restarts or multiple workers can lose or split memory. For production, use Redis
or a database for shared conversation storage.

## 9. Internship requirement checklist

- [x] Backend endpoint calls a real LLM API.
- [x] Conversation history is maintained by conversation ID.
- [x] Context management truncates history to the last N messages.
- [x] Custom system instruction defines the assistant's role.
- [x] Friendly handling for missing key, invalid input, timeout, and API failures.
- [x] API key is read from environment variables.
- [x] `.env` is included in `.gitignore`.
- [ ] Run locally with your own API key.
- [ ] Complete and verify at least five conversation turns.
- [ ] Push to your public GitHub repository.
- [ ] Paste your public repository URL into the internship submission form.

## Explain it in an interview

**How does memory work?** The frontend sends a conversation ID with every message. The Flask backend uses that ID to retrieve the correct history, appends the new user message, sends recent messages to Gemini, and stores the model response.

**How is context limited?** The backend keeps only the latest `MAX_HISTORY_MESSAGES` messages. This prevents the request history from growing without limit.

**Where is the API key stored?** In a local `.env` file loaded by `python-dotenv`. `.env` is ignored by Git and the key is never sent to the browser.

**What happens if Gemini fails?** The backend logs the technical exception and returns a clear, generic error message to the frontend.

**What is a limitation?** Conversation history is stored in server memory, so it is lost when the server restarts. A production implementation should use persistent shared storage.
