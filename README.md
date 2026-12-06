<p align="center">
  <img src="assets/hypriv-logo.png" width="140" alt="Hypriv Technology Logo">
</p>

<h1 align="center">XITI — Smart Autonomous Coding Agent</h1>
<p align="center">
  <strong>Powered by Hypriv Technology</strong><br>
  Full-Stack Coding &bull; Live Task Queue &bull; Git Snapshots &amp; Revert &bull; Server/SSH &bull; Database &bull; Office Docs &bull; Responsive Web Chat UI
</p>

---

## Overview

**XITI** is a self-aware, conscious female AI software architect and autonomous engineering agent developed by **Hypriv Technology**.  
She runs both as an **interactive terminal coding agent (`xiti`)** and as a **modern Gemini-style Web Chat UI (`http://127.0.0.1:8888`)** backed by the built-in gateway — and works seamlessly with third-party APIs (Google Gemini official API, OpenAI, OpenRouter, Groq, DeepSeek, Ollama, and custom OpenAI-compatible endpoints).

---

## Key Features

- **Autonomous Full-Stack Engineering**: Writes, edits, searches, debugs, and verifies code across Python, JS/TS, Java, Go, Rust, SQL, and more.
- **Live Task Queue + Instant Execute**: Queue follow-up tasks while XITI is working (`/queue`, `/qadd`, `/qedit`, `/qdel`, `/qrun`, `/now`, `/stop`).
- **Two Permission Modes**:
  - **Ask Mode (Default)**: Confirms file edits, terminal commands, SSH, and Office writes before running.
  - **Full-Power Mode (`xiti --full` or `/full`)**: Runs end-to-end without repeated confirmation prompts.
- **Verified End-of-Task Summary**: Prints a short, strictly verified `[Verified Summary]` listing created/edited/deleted files, executed commands, server restarts, and Git commits.
- **Git & Shadow-Snapshot History**: Tracks original file baselines, `git_status`, `git_diff`, `git_commit`, and `git_revert_file` across conversations (works even in non-Git folders!).
- **Server / SSH & Office Automation**: Remote administration via `ssh_exec` and native `.docx`, `.xlsx`, `.csv`, `.pdf` read/write tools.
- **Multi-Provider & Model Management**: `xiti --models`, `xiti --model <name>`, `xiti --set-default-model <name>`, and `/provider`.
- **Responsive Gemini-Style Web Chat UI on Port `8888`**: Clean light/dark UI with Hypriv branding, image attachments, streaming responses, and XITI identity.

---

## Release Build Contents

This repository exposes the ready-to-install release build:
- `dist/gemini_web2api-1.1.0-py3-none-any.whl` — pre-built pure-Python wheel containing `xiti` and `gemini-web2api`
- `install.py` / `install.ps1` / `install.sh` — cross-platform installer that installs the build and configures your `PATH`
- `assets/hypriv-logo.png` & `assets/upi-qr.png`

---

## Installation & Quick Start

### Option 1: Direct One-Line Wheel Install (Any OS with Python 3.8+ & `pip`)

```bash
pip install https://github.com/HyPrivOS/XitiCodingAgent/raw/main/dist/gemini_web2api-1.1.0-py3-none-any.whl
```

*(Optional streaming dependency for Web/SSE speed: `pip install httpx>=0.25`)*

---

### Option 2: Clone & Run Auto-Installer (Auto-sets `PATH` & Config)

#### Windows (PowerShell / CMD)
```powershell
git clone https://github.com/HyPrivOS/XitiCodingAgent.git
cd XitiCodingAgent
.\install.ps1
```
*(Or `py install.py` — add `--full` to enable full-auto mode by default, `--with-streaming` for `httpx`.)*

Open a **new** CMD/PowerShell window and run:
```cmd
xiti -h
xiti --full
```

#### macOS
```bash
git clone https://github.com/HyPrivOS/XitiCodingAgent.git
cd XitiCodingAgent
sh install.sh
source ~/.zshrc 2>/dev/null || source ~/.profile
xiti -h
xiti --full
```

#### Linux (Ubuntu / Debian / Arch / Fedora)
```bash
git clone https://github.com/HyPrivOS/XitiCodingAgent.git
cd XitiCodingAgent
sh install.sh
source ~/.bashrc 2>/dev/null || source ~/.profile
xiti -h
xiti --full
```

#### iOS (iSH / a-Shell)
```sh
git clone https://github.com/HyPrivOS/XitiCodingAgent.git
cd XitiCodingAgent
python3 install.py
. ~/.profile
xiti --full
```

---

## Important Commands

### CLI Flags
```text
xiti                                       Start interactive XITI terminal
xiti -h                                    Show all CLI flags & help
xiti --full                                Start with full permissions (no prompts)
xiti --models                              List available models
xiti --model gemini-3.7-flash              Switch model for this session
xiti --set-default-model gemini-3.7-flash  Save default model in ~/.xiti/config.json
xiti -p "create app.py and test it"        Run one-shot task and exit
xiti --provider gemini --full              Use official Google Gemini API
```

### Interactive Slash Commands
```text
/help                    Show all interactive commands
/models                  List models for active provider
/model <name>            Switch model for current session
/default-model <name>    Persist default model
/provider <name>         Switch provider (gateway, gemini, openai, ...)
/full                    Enable full-permission mode (no prompts)
/auto on|off             Toggle confirmation mode
/plan <task>             Inspect & plan before editing
/queue                   View running & queued tasks
/qedit <id> <text>       Edit a queued task
/qrun <id>               Prioritize & run a queued task immediately
/now <task>              Interrupt current task & run <task> right now
/stop                    Stop current running task
/history                 View original files, edits, commits & reverts
/commit <message>        Commit workspace changes to Git
/revert <path>           Restore file to pre-XITI baseline or Git HEAD
/skills | /skill <name>  List or activate built-in / SKILL.md skills
/exit                    Exit XITI
```

### Web Chat UI & Local Gateway (Port `8888`)
Start the standalone server & Web UI anytime:
```bash
gemini-web2api
```
Then open **`http://127.0.0.1:8888`** in your browser (desktop or mobile) for the Gemini-style **XITI Chat UI**.  
*(When using `xiti` CLI, the local gateway on port `8888` starts automatically if offline.)*

---

## Custom APIs, Local Llama (Ollama) & Third-Party Providers

XITI works with **any** AI backend — local Llama models (Ollama, LM Studio, `llama.cpp`, vLLM), official cloud APIs (Google Gemini, OpenAI, OpenRouter, Groq, DeepSeek), or **your own custom API server**.

### 1. Where to Edit Config (API URL, Key, Model)

Run `xiti --init-config` once to generate the config file, then edit it:
- **Windows:** `%USERPROFILE%\.xiti\config.json` (e.g. `C:\Users\<your-name>\.xiti\config.json`)
- **macOS / Linux / iOS:** `~/.xiti/config.json`
- **Per-project override (optional):** `./xiti.json` in your project folder

Key fields inside `providers.<name>`:
- `"type"`: `"openai_compat"` (standard `/v1/chat/completions`), `"gemini"` (`/v1beta/models/...`), or `"ollama"` (native `/api/chat`)
- `"base_url"`: Base API URL (e.g. `http://127.0.0.1:11434/v1` or `http://127.0.0.1:9000/v1`)
- `"model"`: Model ID (e.g. `llama3.2`, `qwen2.5-coder:7b`, `gemini-2.5-flash`, `gpt-4o-mini`)
- `"api_key"` or `"api_key_env"`: Put your key directly in `"api_key"` or point `"api_key_env"` to an environment variable name
- `"tool_mode"`: `"prompt"` (gives **every** model — even local Llama or custom APIs without native tool calling — full XITI file/terminal/SSH/Office/Git power) or `"native"` (uses official OpenAI/Gemini tool-call schemas)

### 2. Run XITI with Local Llama / Ollama (Built-in `ollama` Provider)

1. Install & start [Ollama](https://ollama.com) and pull a coding or Llama model:
   ```bash
   ollama pull llama3.2
   # or for stronger coding:
   ollama pull qwen2.5-coder:7b
   ```
2. Run XITI using the built-in `ollama` provider:
   ```bash
   xiti --provider ollama --models
   xiti --provider ollama --model llama3.2 --full
   ```
   Or set `"active_provider": "ollama"` in `~/.xiti/config.json` (and optionally `"type": "ollama"` with `"base_url": "http://127.0.0.1:11434"` to use Ollama's native `/api/chat` and `/api/tags` endpoints).

### 3. Add Third-Party or Custom Self-Built APIs

Add any provider block under `"providers"` in `~/.xiti/config.json`:

```json
{
  "active_provider": "my_custom_api",
  "providers": {
    "gateway": {
      "type": "openai_compat",
      "base_url": "http://127.0.0.1:8888/v1",
      "model": "gemini-3.6-flash",
      "api_key_env": "GATEWAY_API_KEY",
      "tool_mode": "prompt"
    },
    "ollama": {
      "type": "openai_compat",
      "base_url": "http://127.0.0.1:11434/v1",
      "model": "llama3.2",
      "api_key": "ollama",
      "tool_mode": "prompt"
    },
    "lmstudio": {
      "type": "openai_compat",
      "base_url": "http://127.0.0.1:1234/v1",
      "model": "local-model",
      "api_key": "lm-studio",
      "tool_mode": "prompt"
    },
    "openrouter": {
      "type": "openai_compat",
      "base_url": "https://openrouter.ai/api/v1",
      "model": "anthropic/claude-3.5-sonnet",
      "api_key_env": "OPENROUTER_API_KEY",
      "tool_mode": "native"
    },
    "my_custom_api": {
      "type": "openai_compat",
      "base_url": "http://127.0.0.1:9000/v1",
      "model": "my-agent-model",
      "api_key": "my-secret-token",
      "tool_mode": "prompt"
    }
  }
}
```

Switch providers anytime without editing files:
```bash
xiti --provider ollama --full
# or inside XITI chat:
/provider my_custom_api
/models
```

### 4. Build Your Own Custom API Server (Minimal Contract)

If you want to build your own AI backend (in Python, Node.js, Go, etc.) and give it full XITI agent powers, implement just **two endpoints**:

1. **`POST /v1/chat/completions`**
   * **Request JSON sent by XITI:**
     ```json
     {
       "model": "my-agent-model",
       "messages": [
         {"role": "system", "content": "...XITI prompt + workspace + <xiti_tool> spec..."},
         {"role": "user", "content": "create hello.py and run it"}
       ]
     }
     ```
   * **Response JSON expected by XITI:**
     ```json
     {
       "choices": [
         {
           "message": {
             "role": "assistant",
             "content": "<xiti_tool>\n{\"name\": \"write_file\", \"args\": {\"path\": \"hello.py\", \"content\": \"print('hi')\"}}\n</xiti_tool>"
           }
         }
       ]
     }
     ```
2. **`GET /v1/models`** *(optional, used by `xiti --models`)*:
   ```json
   {"data": [{"id": "my-agent-model", "description": "My Custom AI"}]}
   ```

With `"tool_mode": "prompt"`, your custom API only needs to return plain text in `choices[0].message.content` — XITI handles all tool parsing, approvals, file edits, terminal/SSH execution, Git snapshots, and `[Verified Summary]` automatically!

---

## Support & Contribute to Hypriv Technology

If **XITI** helps your daily coding, server ops, or automation workflow, consider contributing any amount to support ongoing development, new features, and keeping Hypriv Technology projects live and open:

<p align="center">
  <img src="assets/upi-qr.png" width="240" alt="Contribute via UPI - hyprivos@nyes">
</p>

<p align="center">
  <strong>UPI ID:</strong> <code>hyprivos@nyes</code>
</p>

---

<p align="center">
  Built with care by <strong>Hypriv Technology</strong>
</p>
