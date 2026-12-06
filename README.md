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
