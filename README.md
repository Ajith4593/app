# 🤖 Julie - Your Personal AI Assistant

Julie is your own personal Jarvis-lite AI assistant that runs on your laptop. It's not just a chatbot—it can control things, automate tasks, remember stuff, and execute commands on your computer.

## ✨ Core Abilities

- 🎤 **Voice Conversation** - Speak to Julie naturally
- 🧠 **Remember Things** - Store and recall personal information
- 🖥️ **Control Apps** - Launch and manage applications
- 🌐 **Search the Internet** - Get information from the web
- 📁 **Read Files** - Access and summarize documents
- ✅ **Manage Tasks** - Keep track of your to-do lists
- 🔧 **Run Scripts** - Execute Python and system commands
- 📞 **Manage Contacts** - Store and recall contact information

## 🚀 Quick Start

### Installation

1. **Clone or download this project**
   ```bash
   cd julie-assistant
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables (optional)**
   ```bash
   cp .env.example .env
   # Edit .env with your API keys
   ```

### Usage

**Text Interface (Recommended for first time):**
```bash
python main.py
```

**Voice Interface (with microphone):**
```bash
python main.py --voice
```

**Quick Command:**
```bash
python main.py --quick "search Python tutorials"
```

**Demo Mode:**
```bash
python main.py --demo
```

**Show Memory Statistics:**
```bash
python main.py --stats
```

## 📝 Example Commands

Julie understands these commands:

```
Julie open Chrome
Julie search Python machine learning
Julie remember my meeting at 5pm
Julie what tasks do I have
Julie read my notes file
Julie summarize this PDF
Julie run my script
Julie remind me about the project
Julie my contacts
Julie shutdown the system
```

## 🏗️ Architecture

```
Mic Input (Audio)
    ↓
Speech to Text (Whisper)
    ↓
Intent Detection (LLM or Pattern Matching)
    ↓
Task Router
    ↓
Tool Execution (Apps, Web, Files, System)
    ↓
Response Generation
    ↓
Text to Speech (pyttsx3 or ElevenLabs)
    ↓
Audio Output (Speaker)
```

## 📂 Project Structure

```
julie-assistant/
├── brain/
│   ├── llm_engine.py          # LLM for intent parsing
│   └── intent_parser.py        # Pattern-based intent parsing
├── voice/
│   ├── microphone.py           # Audio recording
│   ├── stt.py                  # Speech-to-text (Whisper)
│   └── tts.py                  # Text-to-speech
├── memory/
│   └── memory_manager.py       # SQLite memory system
├── tools/
│   ├── open_app.py             # App control
│   ├── web_search.py           # Web search
│   ├── file_reader.py          # File operations
│   └── system_control.py       # System commands
├── core/
│   ├── assistant.py            # Main assistant class
│   └── task_router.py          # Routes tasks to tools
├── database/
│   └── memory.db               # SQLite database (auto-created)
├── main.py                     # Entry point
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## 🔧 Configuration

### Environment Variables

Create a `.env` file in the project root:

```env
# OpenAI API (for LLM-based intent parsing)
OPENAI_API_KEY=sk-...

# ElevenLabs API (for premium text-to-speech)
ELEVENLABS_API_KEY=...

# News API (optional, for news feature)
NEWS_API_KEY=...
```

### Custom Settings

Edit preferences in your code:

```python
from core.assistant import Julie

# Initialize with custom settings
julie = Julie(
    use_llm=True,           # Use OpenAI for intent parsing
    use_elevenlabs=False    # Use free pyttsx3
)
```

## 🎯 Features Breakdown

### 1. Voice Input
- Records audio from microphone
- Converts to text using OpenAI Whisper
- Supports silence detection for hands-free operation

### 2. Intent Detection
- **Pattern-Based (Default)**: Fast, no API needed
- **LLM-Based**: More accurate, uses OpenAI GPT

### 3. Task Execution
Supported actions:
- `open_app` - Launch applications
- `web_search` - Search the web
- `remember` - Store memories
- `task_list` - View tasks
- `read_file` - Read documents
- `summarize` - Summarize text
- `run_script` - Execute Python scripts
- `control` - System control (shutdown, lock, etc.)

### 4. Memory System
SQLite-based persistent memory with tables for:
- General memories
- Tasks and to-do lists
- Reminders with timestamps
- Contact information
- Notes with tags

### 5. Voice Output
- **pyttsx3**: Free, works offline, built-in
- **ElevenLabs**: Premium, natural sounding voices

## 📚 Code Examples

### Use as a Library

```python
from core.assistant import Julie

# Initialize
julie = Julie()

# Execute a command
result = julie.quick_command("search Python tutorials")
print(result)

# Add to memory
julie.memory.remember("My dog's birthday is March 15")

# List tasks
tasks = julie.memory.list_tasks()
print(tasks)

# Cleanup
julie.cleanup()
```

### Create Custom Tools

Extend Julie with custom tools:

```python
from tools.open_app import AppController

class MyCustomTool:
    def do_something(self, param):
        # Your implementation
        pass

# Then add to task_router...
```

## 🔮 Advanced Features (Coming Soon)

- [x] Voice conversation
- [x] Memory system
- [x] Web search
- [x] File operations
- [x] App control
- [ ] Wake word detection ("Hey Julie")
- [ ] Computer vision (see what's on screen)
- [ ] Auto-coding (write code for you)
- [ ] Calendar integration
- [ ] Email support
- [ ] Desktop automation (click buttons, type)

## 🛠️ Troubleshooting

### "No audio device found"
- Check microphone is connected
- Run with `--voice` flag or use text interface instead

### "OpenAI API error"
- Set `OPENAI_API_KEY` environment variable
- Use pattern-based parsing instead: `Julie(use_llm=False)`

### Dependencies won't install
- Use Python 3.8+: `python --version`
- Try: `pip install --upgrade pip`
- Use virtual environment: `python -m venv venv`

## 📊 Statistics

View your memories with:
```bash
python main.py --stats
```

## 🤝 Contributing

Feel free to extend Julie! Areas to contribute:
- New tools and integrations
- Better intent parsing
- New commands
- Bug fixes

## 📄 License

This project is open source. Use and modify as needed.

## 🎓 Learn More

### Whisper (Speech-to-Text)
- Docs: https://github.com/openai/whisper
- Paper: https://arxiv.org/abs/2212.04356

### OpenAI API
- Docs: https://platform.openai.com/docs

### pyttsx3 (Text-to-Speech)
- Docs: https://github.com/nateshmbhat/pyttsx3

## 🚀 What's Next?

1. **Run the assistant**: `python main.py`
2. **Try some commands** like "search Python tutorials"
3. **Add to memory** with "remember my meeting at 5pm"
4. **Check your tasks** with "what tasks do I have"
5. **Extend with custom tools** for your needs

---

**Julie is your personal assistant. Make her do what YOU need!** 🚀
