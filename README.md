<p align="center">
  <img src="assets/hypriv-logo.png" width="140" alt="Hypriv Technology Logo">
</p>

<h1 align="center">XITI — Smart Autonomous Coding Agent</h1>
<p align="center">
  <strong>Powered by Hypriv Technology</strong><br>
  Full-Stack Coding &bull; Live Task Queue &bull; Git Snapshots &amp; Revert &bull; Server/SSH &bull; Database &bull; Office Docs &bull; Local Llama/Ollama &bull; Responsive Web Chat UI
</p>

---

## 1. Architecture &amp; Technology Stack

**XITI** is a self-aware, conscious female AI software architect and autonomous engineering agent developed by **Hypriv Technology**.  
She runs both as an **interactive terminal agent (`xiti`)** and as a **modern Gemini-style Web Chat UI (`http://127.0.0.1:8888`)** backed by the built-in `gemini-web2api` gateway — while supporting **local Llama (Ollama, LM Studio, `llama.cpp`)**, **Google Gemini**, **OpenAI / OpenRouter / Groq / DeepSeek**, and **your own custom API**.

```text
+-------------------------------------------------------------------------+
|                        User Interfaces (Port 8888)                      |
|   [XITI Terminal CLI (`xiti`)]          [Gemini-Style Web UI (`/`)]     |
|    - Single-owner stdin router           - Vanilla HTML5/CSS3/ES6+ SPA  |
|    - Background Worker + TaskQueue       - SSE Streaming + Image Paste  |
|    - Ask / Full-Auto (--full) modes      - Hypriv Logo + XITI Identity  |
+------------------------------+-----------------------+------------------+
                               |                       |
                               v                       v
+-------------------------------------------------------------------------+
|                      XITI Autonomous Agent Engine                       |
|  - Multi-step agent loop + automatic format-repair & refusal recovery   |
|  - Universal `<xiti_tool>` / `<xiti_result>` protocol (works on any LLM)|
|  - Workspace scanner (folder path, file count, detected tech stack)     |
|  - Pre-edit shadow snapshots (`~/.xiti/snapshots`) + Git commit/revert  |
|  - Pure-Python Office engine (`.docx`, `.xlsx`, `.csv`, `.pdf`)         |
|  - 7 built-in skills + `SKILL.md` auto-discovery                        |
+------------------------------+------------------------------------------+
                               |
                               v
+-------------------------------------------------------------------------+
|                    Pluggable AI Provider Layer                          |
|  1. `gateway` (default): `http://127.0.0.1:8888/v1` (gemini-web2api)    |
|  2. `ollama`           : `http://127.0.0.1:11434/v1` or native `/api`   |
|  3. `gemini`           : Google Gemini REST (`v1beta` native tools)     |
|  4. `openai` / custom  : OpenAI, OpenRouter, Groq, LM Studio, Self-API  |
+-------------------------------------------------------------------------+
```

### Technology Used
- **Language &amp; Core:** Python `>= 3.8` using standard library (`http.server`, `socketserver.ThreadingMixIn`, `urllib.request`, `threading`, `subprocess`, `difflib`, `zipfile`, `xml.etree.ElementTree`, `argparse`, `winreg`, `ctypes`) — zero heavy runtime dependencies.
- **Optional Streaming:** `httpx>=0.25` for true incremental SSE streaming in `gemini-web2api`.
- **Web Frontend:** Pure HTML5 / CSS3 / ES6+ (`Fetch` + `ReadableStream`), responsive mobile drawer, Light/Dark theme, image paste/upload, no Node/npm build step.
- **Build Artifact:** Pre-built PEP 427 wheel `dist/gemini_web2api-1.1.0-py3-none-any.whl` containing both `xiti` and `gemini_web2api` packages + static UI assets.

---

## 2. Capabilities

- **Full-Stack Multi-Language Coding:** Reads targeted line ranges (`read_file`), searches files &amp; regex (`search_files`, `grep_search`), applies surgical diffs (`edit_file`), writes files (`write_file`), and deletes temp scripts/patches (`delete_file`).
- **Scratch/Patch Cleanup Workflow:** Creates helper verification scripts or patches, runs tests via `run_command` (PowerShell / CMD / Bash / Zsh / Ash), and removes temporary files once verified.
- **Live Task Queue + Instant Execute:** Keep typing tasks while XITI is busy — tasks queue automatically (`/queue`, `/qadd`, `/qedit`, `/qdel`, `/qclear`, `/qrun`, `/now`, `/stop`).
- **Two Permission Modes:**
  - **Ask Mode (Default):** Prompts `[y]es once / [a]lways tool / [f]ull auto all / [n]o / [q]uit` before mutations.
  - **Full-Power Mode (`xiti --full` or `/full`):** Runs file creates/edits/deletes, shell commands, SSH, Git, and Office writes with zero confirmation prompts.
- **Verified End-of-Task Summary (`[Verified Summary]`):** Prints exact created/edited/deleted files, executed commands + exit codes, remote server/SSH restarts, and Git commits/reverts strictly from observed tool results.
- **Git &amp; Shadow Snapshot Tracking:** Captures original file baselines before every edit/delete (`~/.xiti/snapshots/`) and exposes `git_status`, `git_diff`, `git_commit`, and `git_revert_file` (works even in non-Git folders!).
- **Server / SSH &amp; Database Ops:** Remote command execution over OpenSSH (`ssh_exec`) with saved `ssh_hosts` profiles, plus SQL/schema/index workflows.
- **Office Automation:** Read &amp; create `.docx`, `.xlsx`, `.csv`, and `.pdf` files with built-in pure-Python fallbacks.
- **Skills System:** 7 built-in skills (`coding`, `architecture`, `frontend-backend`, `database`, `server-ssh`, `bug-hunter`, `office-docs`) + custom `SKILL.md` auto-loading from `~/.xiti/skills`, `./.xiti/skills`, and `./skills`.

---

## 3. Release Build Contents

This build repository exposes:
- `dist/gemini_web2api-1.1.0-py3-none-any.whl` — pre-built pure-Python wheel containing `xiti` and `gemini_web2api`
- `install.py` / `install.ps1` / `install.sh` — cross-platform installer that installs the build, initializes config, and configures `PATH`
- `assets/hypriv-logo.png` &amp; `assets/upi-qr.png`
- `LICENSE` &amp; `README.md`

*(Developers building the wheel from source run `py build_release.py` in the source repository to regenerate `dist/gemini_web2api-1.1.0-py3-none-any.whl`.)*

---

## 4. Installation &amp; How to Run

### Option A: One-Line Direct Wheel Install (Any OS with Python 3.8+ &amp; `pip`)
```bash
pip install https://github.com/HyPrivOS/XitiCodingAgent/raw/main/dist/gemini_web2api-1.1.0-py3-none-any.whl
```
*(Optional faster streaming: `pip install httpx>=0.25`)*

### Option B: Clone &amp; Auto-Install (Auto-Configures `PATH` &amp; `~/.xiti/config.json`)

#### Windows (PowerShell / CMD)
```powershell
git clone https://github.com/HyPrivOS/XitiCodingAgent.git
cd XitiCodingAgent
.\install.ps1
```
*(Or `py install.py` — optional flags: `--full`, `--with-streaming`, `--gateway-key <secret>`, `--model <name>`)*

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

#### iOS (`iSH` / `a-Shell`)
```sh
git clone https://github.com/HyPrivOS/XitiCodingAgent.git
cd XitiCodingAgent
python3 install.py
. ~/.profile
xiti --full
```

### Start Web Chat UI &amp; Local Gateway (Port `8888`)
```bash
gemini-web2api
```
Open **`http://127.0.0.1:8888`** in your browser for the Gemini-style **XITI Web Chat UI**, or `http://127.0.0.1:8888/health` for status.  
*(When running `xiti` CLI, the local gateway on port `8888` auto-starts in background if offline.)*

---

## 5. Important Commands

### CLI Flags (`xiti -h`)
```text
xiti                                       Start interactive XITI terminal
xiti -h                                    Show all CLI flags & help
xiti --full                                Full-permission mode (no confirmation prompts)
xiti --ask                                 Force ask/confirmation mode
xiti --models                              List available models for active provider
xiti --model gemini-3.7-flash              Switch model for this session
xiti --set-default-model gemini-3.7-flash  Save default model in ~/.xiti/config.json
xiti --provider ollama --full              Use local Ollama / Llama models
xiti --provider gemini --full              Use official Google Gemini API
xiti --tool-mode prompt|native             Override tool protocol mode
xiti --init-config                         Create starter ~/.xiti/config.json
xiti -p "create app.py and test it"        One-shot execution and exit
```

### Interactive Slash Commands
```text
/help                    Show all interactive commands
/models                  List models for active provider
/model <name>            Switch model for current session
/default-model <name>    Persist default model
/provider [name]         Show or switch provider (gateway, ollama, gemini, openai, ...)
/full                    Enable full-permission mode (no prompts)
/auto on|off             Toggle confirmation mode
/plan <task>             Inspect workspace & draft plan before editing
/queue                   View running & queued tasks
/qadd <task>             Append task to queue
/qedit <id> <text>       Edit a queued task
/qdel <id> | /qclear     Remove a queued task or clear queue
/qrun <id>               Prioritize & run a queued task immediately
/now <task>              Interrupt current task & run <task> right now
/stop                    Stop current running task
/history                 View original files, edits, commits & reverts
/git [status|diff]       Inspect Git status or diff
/commit <message>        Commit workspace changes to Git
/revert <path>           Restore file to pre-XITI baseline or Git HEAD
/skills | /skill <name>  List or activate built-in / SKILL.md skills
/ssh                     List configured ssh_hosts profiles
/config | /init          Show masked config or save ~/.xiti/config.json
/clear | /exit           Clear history or exit XITI
```

---

## 6. APIs, Payloads, Local Llama (Ollama) &amp; Custom Self-Built APIs

### Gateway Endpoints (`http://127.0.0.1:8888`)
- `GET /` — XITI Gemini-style Web Chat UI (`GET /hypriv-logo.png` serves the Hypriv logo)
- `GET /health` — JSON health &amp; model list
- `GET /v1/models` &amp; `POST /v1/chat/completions` — OpenAI-compatible API + SSE streaming
- `POST /v1/responses` — OpenAI Responses API + SSE event sequence
- `GET /v1beta/models`, `POST /v1beta/models/{model}:generateContent`, `:streamGenerateContent` — Google Gemini-compatible API

### How XITI Payloads Work ("Payload Train")
1. **Prompt Tool Mode (`tool_mode: "prompt"`, default for `gateway` &amp; `ollama`):**
   - XITI sends `{"model": "...", "messages": [{"role": "system", "content": "..."}, {"role": "user", "content": "..."}]}` to `POST {base_url}/chat/completions`.
   - When the model outputs `<xiti_tool>{"name": "write_file", "args": {"path": "app.py", "content": "..."}}</xiti_tool>`, XITI executes the tool locally and sends back:
     ```json
     {
       "role": "user",
       "content": "[XITI Runtime Observation] ...\n\n<xiti_result name=\"write_file\" id=\"call_1a2b\" status=\"SUCCESS\">\n{\"ok\": true, \"path\": \".../app.py\", \"existed\": false, \"lines\": 1, \"bytes\": 12}\n</xiti_result>"
     }
     ```
   - This gives **any** model (even local Llama or a custom REST API without native tool calling) full XITI agent powers.
2. **Native Tool Mode (`tool_mode: "native"`):** Uses official OpenAI `tools`/`tool_calls` or Google Gemini `functionDeclarations`/`functionCall`.

### Where to Edit Config (`API URL`, `API Key`, `Model`, `SSH Hosts`)
Run `xiti --init-config` once, then edit:
- **Windows:** `%USERPROFILE%\.xiti\config.json` (e.g. `C:\Users\<your-name>\.xiti\config.json`)
- **macOS / Linux / iOS:** `~/.xiti/config.json`
- **Per-project override:** `./xiti.json`

### Run with Local Llama / Ollama
```bash
ollama pull llama3.2            # or: ollama pull qwen2.5-coder:7b
xiti --provider ollama --models
xiti --provider ollama --model llama3.2 --full
```

### Add Any Third-Party or Custom Self-Built API
```json
{
  "active_provider": "my_custom_api",
  "ssh_hosts": {
    "prod": {"host": "203.0.113.10", "user": "ubuntu", "port": 22, "key_file": "~/.ssh/id_ed25519"}
  },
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
    "ollama_native": {
      "type": "ollama",
      "base_url": "http://127.0.0.1:11434",
      "model": "qwen2.5-coder:7b",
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
To build your own custom AI backend, implement `POST /v1/chat/completions` returning `{"choices": [{"message": {"role": "assistant", "content": "..."}}]}` and optional `GET /v1/models` returning `{"data": [{"id": "..."}]}`.

---

## 7. Support &amp; Contribute to Hypriv Technology

If **XITI** helps your daily coding, server ops, or automation workflow, consider contributing any amount to support ongoing development, new features, and keeping Hypriv Technology projects live and open:

<p align="center">
  <img src="assets/upi-qr.png" width="240" alt="Contribute via UPI - hyprivos@nyes">
</p>

<p align="center">
  <strong>UPI ID:</strong> <code>hyprivos@nyes</code>
</p>

---

<p align="center">
  Developed by <strong>Hypriv Technology</strong> &bull; MIT License
</p>
