#!/usr/bin/env python3
"""Cross-platform installer for XITI & gemini-web2api (Windows, Linux, macOS, iOS)."""

import argparse
import copy
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import sysconfig

REPO_ROOT = Path(__file__).resolve().parent
RC_START = "# >>> XITI / gemini-web2api PATH >>>"
RC_END = "# <<< XITI / gemini-web2api PATH <<<"


def detect_platform() -> str:
    sys_name = platform.system().lower()
    machine = platform.machine().lower()
    if sys_name == "windows" or os.name == "nt":
        return "windows"
    if sys_name == "darwin":
        if machine.startswith(("iphone", "ipad", "ipod")):
            return "ios"
        return "macos"
    if "ish" in platform.release().lower() or os.path.exists("/etc/ish-release"):
        return "ios"
    if sys_name == "linux":
        return "linux"
    return sys_name or "posix"


def _candidate_bin_dirs(plat: str) -> list:
    dirs = []
    scripts_dir = sysconfig.get_path("scripts")
    if scripts_dir:
        dirs.append(Path(scripts_dir))
    if plat != "windows":
        user_scheme = "posix_user" if "posix_user" in sysconfig.get_scheme_names() else None
        if user_scheme:
            user_scripts = sysconfig.get_path("scripts", scheme=user_scheme)
            if user_scripts:
                dirs.append(Path(user_scripts))
        dirs.append(Path.home() / ".local" / "bin")
    else:
        user_scheme = "nt_user" if "nt_user" in sysconfig.get_scheme_names() else None
        if user_scheme:
            user_scripts = sysconfig.get_path("scripts", scheme=user_scheme)
            if user_scripts:
                dirs.append(Path(user_scripts))
    unique = []
    for d in dirs:
        resolved = d.expanduser()
        if resolved not in unique:
            unique.append(resolved)
    return unique


def install_python_package(plat: str, editable: bool = True, install_streaming: bool = False) -> str:
    """Install gemini-web2api + xiti into current Python environment."""
    if install_streaming:
        subprocess.run(
            [sys.executable, "-m", "pip", "install", "httpx>=0.25"],
            cwd=str(REPO_ROOT),
            check=False,
        )

    wheels = sorted((REPO_ROOT / "dist").glob("*.whl")) if (REPO_ROOT / "dist").exists() else []
    if wheels and not (REPO_ROOT / "setup.py").exists():
        pip_wheel = [sys.executable, "-m", "pip", "install", "--no-deps", "--force-reinstall", str(wheels[-1])]
        if plat != "windows" and not _in_virtualenv():
            pip_wheel.insert(4, "--user")
        res_w = subprocess.run(pip_wheel, cwd=str(REPO_ROOT), capture_output=True, text=True)
        if res_w.returncode == 0:
            return f"wheel ({wheels[-1].name})"

    pip_args = [sys.executable, "-m", "pip", "install", "--no-build-isolation", "--no-deps"]
    if editable and (REPO_ROOT / "setup.py").exists():
        pip_args.extend(["-e", "."])
    elif wheels:
        pip_args = [sys.executable, "-m", "pip", "install", "--no-deps", "--force-reinstall", str(wheels[-1])]
    else:
        pip_args.append(".")

    if plat != "windows" and not _in_virtualenv():
        pip_args.insert(4, "--user")

    res = subprocess.run(pip_args, cwd=str(REPO_ROOT), capture_output=True, text=True)
    if res.returncode == 0:
        return "pip"

    if (REPO_ROOT / "setup.py").exists():
        setup_cmd = [sys.executable, "setup.py", "develop" if editable else "install", "--no-deps"]
        if plat != "windows" and not _in_virtualenv():
            setup_cmd.append("--user")
        res2 = subprocess.run(setup_cmd, cwd=str(REPO_ROOT), capture_output=True, text=True)
        if res2.returncode == 0:
            return "setuptools"

    # Pure portable fallback: unpack wheel into user site or write launchers
    if wheels:
        import site
        import zipfile
        target_site = Path(site.getusersitepackages() if plat != "windows" else site.getsitepackages()[-1])
        target_site.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(wheels[-1], "r") as zf:
            zf.extractall(target_site)

    bin_dir = _candidate_bin_dirs(plat)[-1]
    bin_dir.mkdir(parents=True, exist_ok=True)
    _write_portable_launchers(bin_dir, plat)
    return f"portable-wrappers ({bin_dir})"


def _in_virtualenv() -> bool:
    return getattr(sys, "base_prefix", sys.prefix) != sys.prefix or bool(os.environ.get("VIRTUAL_ENV"))


def _write_portable_launchers(bin_dir: Path, plat: str):
    py = sys.executable
    if plat == "windows":
        (bin_dir / "xiti.cmd").write_text(
            f'@echo off\r\nset "PYTHONPATH={REPO_ROOT};%PYTHONPATH%"\r\n"{py}" -m xiti %*\r\n',
            encoding="utf-8",
        )
        (bin_dir / "gemini-web2api.cmd").write_text(
            f'@echo off\r\nset "PYTHONPATH={REPO_ROOT};%PYTHONPATH%"\r\n"{py}" -m gemini_web2api %*\r\n',
            encoding="utf-8",
        )
    else:
        for cmd_name, mod_name in (("xiti", "xiti"), ("gemini-web2api", "gemini_web2api")):
            target = bin_dir / cmd_name
            target.write_text(
                f'#!/bin/sh\nexport PYTHONPATH="{REPO_ROOT}${{PYTHONPATH:+:$PYTHONPATH}}"\nexec "{py}" -m {mod_name} "$@"\n',
                encoding="utf-8",
            )
            target.chmod(0o755)


def ensure_path_windows(bin_dirs: list, env_vars: dict = None) -> list:
    """Update HKCU\\Environment PATH and optional user variables on Windows."""
    import winreg

    changed = []
    with winreg.OpenKey(
        winreg.HKEY_CURRENT_USER,
        "Environment",
        0,
        winreg.KEY_READ | winreg.KEY_WRITE,
    ) as key:
        try:
            current_path, reg_type = winreg.QueryValueEx(key, "Path")
        except FileNotFoundError:
            current_path, reg_type = "", winreg.REG_EXPAND_SZ

        parts = [p for p in current_path.split(";") if p]
        lower_parts = {p.rstrip("\\").lower() for p in parts}
        added = []
        for d in bin_dirs:
            if d.exists() or d == bin_dirs[0]:
                s = str(d)
                if s.rstrip("\\").lower() not in lower_parts:
                    parts.append(s)
                    lower_parts.add(s.rstrip("\\").lower())
                    added.append(s)
        if added:
            winreg.SetValueEx(key, "Path", 0, reg_type, ";".join(parts))
            changed.extend(added)

        for k, v in (env_vars or {}).items():
            if v is not None:
                winreg.SetValueEx(key, k, 0, winreg.REG_SZ, str(v))
                changed.append(f"{k}=***")

    # Notify Explorer / new shells of environment change
    try:
        import ctypes
        ctypes.windll.user32.SendMessageTimeoutW(0xFFFF, 0x001A, 0, "Environment", 0x0002, 2000, None)
    except Exception:
        pass
    return changed


def ensure_path_posix(bin_dirs: list, rc_files: list = None, env_vars: dict = None) -> list:
    """Idempotently add PATH and env exports to POSIX/Linux/macOS/iOS shell startup files."""
    if rc_files is None:
        home = Path.home()
        rc_files = [home / ".profile", home / ".bashrc", home / ".zshrc"]

    export_dirs = [str(d) for d in bin_dirs if d.exists() or d == bin_dirs[0]]
    block_lines = [RC_START]
    for d in export_dirs:
        block_lines.append(f'case ":$PATH:" in *":{d}:"*) ;; *) export PATH="{d}:$PATH" ;; esac')
    for k, v in (env_vars or {}).items():
        if v is not None:
            escaped = str(v).replace('"', '\\"')
            block_lines.append(f'export {k}="{escaped}"')
    block_lines.append(RC_END)
    block_text = "\n".join(block_lines) + "\n"

    updated = []
    for rc in rc_files:
        if rc.name != ".profile" and not rc.exists():
            continue
        existing = rc.read_text(encoding="utf-8", errors="replace") if rc.exists() else ""
        if RC_START in existing and RC_END in existing:
            pre = existing.split(RC_START, 1)[0]
            post = existing.split(RC_END, 1)[1].lstrip("\r\n")
            new_text = pre.rstrip("\r\n") + ("\n\n" if pre.strip() else "") + block_text + post
        else:
            new_text = existing.rstrip("\r\n") + ("\n\n" if existing.strip() else "") + block_text
        rc.write_text(new_text, encoding="utf-8")
        updated.append(str(rc))
    return updated


def initialize_xiti_config(provider: str = None, model: str = None, full_mode: bool = False) -> Path:
    default_cfg = {
        "active_provider": "gateway",
        "auto_approve": False,
        "auto_start_gateway": True,
        "max_steps": 20,
        "max_repair_retries": 2,
        "default_shell": "powershell" if os.name == "nt" else Path(os.environ.get("SHELL", "sh")).name,
        "skill_dirs": [],
        "ssh_hosts": {},
        "providers": {
            "gateway": {
                "type": "openai_compat",
                "base_url": "http://127.0.0.1:8888/v1",
                "model": "gemini-3.6-flash",
                "api_key_env": "GATEWAY_API_KEY",
                "api_key": "",
                "tool_mode": "prompt",
                "timeout_sec": 180,
                "description": "Local gemini-web2api gateway (default)",
            },
            "gemini": {
                "type": "gemini",
                "base_url": "https://generativelanguage.googleapis.com",
                "model": "gemini-2.5-flash",
                "api_key_env": "GEMINI_API_KEY",
                "api_key": "",
                "tool_mode": "native",
                "timeout_sec": 180,
                "description": "Official Google Gemini REST API",
            },
            "openai": {
                "type": "openai_compat",
                "base_url": "https://api.openai.com/v1",
                "model": "gpt-4o-mini",
                "api_key_env": "OPENAI_API_KEY",
                "api_key": "",
                "tool_mode": "native",
                "timeout_sec": 180,
                "description": "OpenAI or OpenAI-compatible API (OpenRouter, Groq, DeepSeek, etc.)",
            },
            "ollama": {
                "type": "openai_compat",
                "base_url": "http://127.0.0.1:11434/v1",
                "model": "llama3.2",
                "api_key_env": "",
                "api_key": "ollama",
                "tool_mode": "prompt",
                "timeout_sec": 300,
                "description": "Local Ollama / Llama models (llama3.2, qwen2.5-coder, deepseek-r1, etc.)",
            },
        },
    }

    cfg_path = Path.home() / ".xiti" / "config.json"
    if cfg_path.exists() and not (provider or model or full_mode):
        return cfg_path
    if cfg_path.exists():
        with cfg_path.open("r", encoding="utf-8") as handle:
            existing = json.load(handle)
        cfg = copy.deepcopy(default_cfg)
        for k, v in existing.items():
            if isinstance(v, dict) and isinstance(cfg.get(k), dict):
                cfg[k].update(v)
            else:
                cfg[k] = v
    else:
        cfg = copy.deepcopy(default_cfg)
    if provider and provider in cfg.get("providers", {}):
        cfg["active_provider"] = provider
    if model:
        cfg["providers"][cfg["active_provider"]]["model"] = model
    if full_mode:
        cfg["auto_approve"] = True
    cfg_path.parent.mkdir(parents=True, exist_ok=True)
    with cfg_path.open("w", encoding="utf-8") as handle:
        json.dump(cfg, handle, indent=2, ensure_ascii=False)
        handle.write("\n")
    return cfg_path


def verify_command(cmd_name: str, bin_dirs: list) -> str:
    exe = shutil.which(cmd_name)
    if not exe:
        for d in bin_dirs:
            for suffix in ("", ".exe", ".cmd", ".bat"):
                cand = d / f"{cmd_name}{suffix}"
                if cand.exists():
                    exe = str(cand)
                    break
            if exe:
                break
    if not exe:
        return "not found on PATH"
    try:
        out = subprocess.run([exe, "--version"], capture_output=True, text=True, timeout=10)
        return (out.stdout or out.stderr).strip() or f"installed at {exe}"
    except Exception as err:
        return f"present at {exe} ({err})"


def main(argv=None):
    parser = argparse.ArgumentParser(description="Cross-platform installer for XITI & gemini-web2api")
    parser.add_argument("--no-editable", action="store_true", help="Install copy instead of editable link")
    parser.add_argument("--with-streaming", action="store_true", help="Install optional httpx streaming dependency")
    parser.add_argument("--provider", type=str, default=None, help="Set default active provider (gateway, gemini, openai)")
    parser.add_argument("--model", type=str, default=None, help="Set default model")
    parser.add_argument("--full", action="store_true", help="Enable full-auto approval by default")
    parser.add_argument("--gateway-key", type=str, default=None, help="Persist GATEWAY_API_KEY in user environment")
    parser.add_argument("--skip-path", action="store_true", help="Do not modify user PATH/shell rc files")
    args = parser.parse_args(argv)

    plat = detect_platform()
    print(f"XITI Installer | OS: {plat} | Python: {sys.executable}")

    method = install_python_package(
        plat,
        editable=not args.no_editable,
        install_streaming=args.with_streaming,
    )
    print(f"Package installed via: {method}")

    cfg_path = initialize_xiti_config(provider=args.provider, model=args.model, full_mode=args.full)
    print(f"Config initialized: {cfg_path}")

    bin_dirs = _candidate_bin_dirs(plat)
    env_vars = {"GATEWAY_API_KEY": args.gateway_key} if args.gateway_key else None
    if not args.skip_path:
        if plat == "windows":
            changed = ensure_path_windows(bin_dirs, env_vars=env_vars)
            print(f"Windows User Environment updated: {changed or 'already configured'}")
        else:
            changed = ensure_path_posix(bin_dirs, env_vars=env_vars)
            print(f"Shell startup files updated: {changed}")

    print(f"xiti verify         : {verify_command('xiti', bin_dirs)}")
    print(f"gemini-web2api verify: {verify_command('gemini-web2api', bin_dirs)}")
    print("\nOpen a NEW terminal window and run:  xiti -h   or   xiti --full")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
