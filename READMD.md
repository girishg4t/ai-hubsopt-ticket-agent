# HubSpot AI Ticket Agent (Local)

A simple local AI agent that creates HubSpot support tickets using a local LLM (Llama 3.1 via Ollama) and PydanticAI.

This project runs entirely on your machine and lets you create tickets using natural language.

---

## Features

- Local AI agent powered by Llama 3.1
- Creates HubSpot tickets automatically
- Simple CLI chat interface
- No server required
- Runs fully local with Ollama

---

## Requirements

- Python 3.10+
- Ollama installed and running
- HubSpot private app token

---

## Installation

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd <repo-folder>
```

---

### 2. Create virtual environment (recommended)

```bash
python -m venv venv
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows
```

---

### 3. Install dependencies

```bash
pip install pydantic-ai[ollama] requests python-dotenv
```

---

### 4. Install and run Ollama

Install Ollama from:

```
https://ollama.com
```

Start the Ollama server:

```bash
ollama serve
```

Pull the Llama 3.1 model:

```bash
ollama pull llama3.1
```

Test Ollama:

```bash
ollama run llama3.1
```

---

### 5. Configure environment variables

Create a `.env` file:

```
HUBSPOT_TOKEN=your_hubspot_private_app_token
```

To get a token:

1. Open HubSpot Settings
2. Go to Private Apps
3. Create an app
4. Enable permissions:

```
crm.objects.tickets.write
crm.objects.tickets.read
```

---

## Usage

Run the agent:

```bash
python hubspot_agent.py
```

Example:

```
You: create a ticket saying login is broken and users cannot access dashboard
Agent: Ticket created! ID: 123456
```

Type `exit` to quit.

---

## Project Structure

```
.
├── hubspot_agent.py
├── .env
├── README.md
```

---

## How It Works

1. User enters a request in natural language
2. AI extracts ticket title and description
3. Agent calls HubSpot API
4. Ticket is created automatically

---

## Troubleshooting

### Unknown model error

Ensure Ollama plugin is installed:

```bash
pip install pydantic-ai[ollama]
```

And Ollama is running:

```bash
ollama serve
```

---

### Ollama not responding

Verify:

```bash
ollama run llama3.1
```

---

## Future Improvements

- FastAPI server
- Web UI
- Voice interface
- Ticket categorization
- Customer lookup automation

---

## License

MIT License
