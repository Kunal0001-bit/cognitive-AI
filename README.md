# Cognitive AI V3

A commercial-grade AI Desktop Assistant built with Python + PySide6.
Powered by Groq Llama 3.3, ChromaDB memory, and a modular tool ecosystem.

---

## Architecture

```text
cognitive-ai-v3/
├── launcher.py              ← GUI entry point  (python launcher.py)
├── main.py                  ← Terminal fallback entry point
├── agent.py                 ← Cognitive orchestrator (Perceive→Plan→Act)
├── brain.py                 ← Groq LLM reasoning & planning
├── memory.py                ← ChromaDB persistent vector memory
├── config.py                ← Central configuration & paths
├── start.bat                ← One-click Windows launcher
├── requirements.txt
│
├── ui/
│   ├── main_window.py       ← Frameless window, title bar, Ctrl+K palette
│   ├── sidebar.py           ← Animated collapsible navigation
│   ├── chat_page.py         ← Async chat with QThread worker
│   ├── memory_page.py       ← Browse & delete ChromaDB memories
│   ├── tools_page.py        ← Visual card grid of registered tools
│   ├── settings_page.py     ← Theme, model & API key configuration
│   ├── analytics_page.py    ← Live CPU / RAM / memory stats
│   ├── profile_page.py      ← User profile, goals, projects
│   ├── workflow_page.py     ← n8n JSON workflow generator
│   ├── theme_manager.py     ← qdarktheme + custom cyberpunk QSS
│   ├── animations.py        ← Fade-in / slide-in helpers
│   └── widgets/
│       ├── chat_bubble.py       ← Markdown-rendered chat messages
│       ├── markdown_renderer.py ← markdown + pygments → HTML
│       ├── glass_panel.py       ← Glassmorphism QWidget
│       ├── gradient_button.py   ← Purple gradient QPushButton
│       ├── status_bar.py        ← Clock, model, status indicator
│       ├── notification.py      ← Animated toast popups
│       └── command_palette.py   ← Ctrl+K spotlight search
│
├── tools/
│   ├── registry.py          ← @register_tool decorator + UI callbacks
│   ├── app_launcher.py      ← Open Windows applications
│   ├── browser.py           ← URLs & multi-platform search
│   ├── whatsapp.py          ← WhatsApp Desktop / Web
│   ├── gmail.py             ← Email draft + send (with confirmation)
│   ├── n8n.py               ← Save n8n workflow JSON
│   ├── filesystem.py        ← Read/write/delete files (with confirmation)
│   ├── system.py            ← Shell commands (with confirmation)
│   └── utilities.py         ← Calculator, time
│
├── memory_store/            ← ChromaDB vector database
├── logs/                    ← app.log, agent.log
└── data/                    ← Generated workflows & files
```

---

## Quick Start

1. **Double-click `start.bat`**
   - Creates a Python virtual environment automatically
   - Installs all dependencies from `requirements.txt`
   - Copies `.env.example` → `.env` on first run

2. **Edit `.env`** — paste your free Groq API key from [console.groq.com](https://console.groq.com)

3. **Double-click `start.bat` again** → the GUI opens

---

## Requirements

| Package | Purpose |
|---|---|
| `PySide6` | Native desktop UI |
| `qdarktheme` | Dark / light theming |
| `groq` | LLM reasoning via Groq API |
| `chromadb` | Local vector memory |
| `python-dotenv` | `.env` loading |
| `psutil` | Live CPU / RAM stats |
| `markdown` + `pygments` | Markdown & code highlighting |

---

## Keyboard Shortcuts

| Shortcut | Action |
|---|---|
| `Ctrl+K` | Open Command Palette |
| `Enter` | Send message |

---

## Example Commands

- *"Open VS Code"*
- *"Search YouTube for Python PySide6 tutorial"*
- *"Create a folder called Projects on my Desktop"*
- *"Generate an n8n workflow to send a Gmail and save it as notify.json"*
- *"What do you remember about me?"*
- *"Draft a professional follow-up email to client@example.com"*

---

## Roadmap

- [ ] Voice input / TTS output
- [ ] Vision — screenshot & screen-reading
- [ ] Ollama local model support
- [ ] PyInstaller `.exe` packaging
- [ ] Plugin marketplace
