# 🤖 AI Code Generation Agent

## Quick Start (3 steps)

### 1. Copy to your project
```bash
cp -r agent /path/to/YourSpringProject/agent
```

### 2. Configure
```bash
cd /path/to/YourSpringProject/agent

# Set your package
nano config.py
# Change: BASE_PACKAGE = "com.yourcompany.app"

# Set API key
cp .env.example .env
nano .env
# Add: GOOGLE_API_KEY=your_actual_key
```

### 3. Run
```bash
pip3 install -r requirements.txt
python3 smart_agent.py
```

Get API key: https://aistudio.google.com/apikey

---

## Usage

```
You: analyze project
🤖 Shows entities, services, controllers

You: create User entity with email and password
🤖 Generates Entity, Repository, Service, Controller

You: how many controllers?
🤖 Answers based on actual files
```

## Commands

| Command | Action |
|---------|--------|
| `analyze project` | Show structure |
| `create [entity]` | Generate code |
| `/clearcache` | Clear cache |
| `/exit` | Exit |

## Files (8 total)

| File | Purpose |
|------|---------|
| smart_agent.py | Main agent |
| accurate_scanner.py | File analysis |
| cache.py | Caching |
| llm_client.py | Gemini API |
| config.py | Settings |
| repo_scan.py | Code scanner |
| output_parser.py | XML parser |
| file_generator.py | File writer |

---

**Simple. Portable. Accurate.** 🎉
