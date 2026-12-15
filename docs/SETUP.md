# SETUP: what to have before any guide

About 15 minutes. You only do this once.

## 1. An AI assistant
Any assistant that can read a long message and keep a conversation: Claude, ChatGPT, Gemini, or a coding agent in your terminal (Claude Code, Codex, Cursor and similar). A coding agent can read the repository directly; point it at [AGENTS.md](../AGENTS.md).

## 2. A terminal and Python 3
- **Windows:** PowerShell 7 and Python 3.11 or newer from python.org (tick "Add to PATH").
- **macOS:** Terminal and `brew install python`.
- **Linux:** your package manager.

Check: `python --version` (or `python3 --version`) prints 3.11 or newer.

## 3. A keychain for secrets
Your secrets go into the operating system's keychain, typed by you, never into the chat:
```text
pip install keyring
python -c "import keyring, getpass; keyring.set_password('my-automations', 'example', getpass.getpass('Value: '))"
```
Your code reads it back with `keyring.get_password('my-automations', 'example')`. On a server, use a file with permission 600 outside the web root instead.

## 4. What each guide adds
| Guide | Extra things to have |
|---|---|
| DIY 01 | Web hosting with PHP 8+, SQLite and cron; a Facebook Page with an Instagram professional account; a Meta developer app |
| DIY 02 | FFmpeg and FFprobe; Python with Pillow |
| DIY 03 | A Gmail or Google Workspace account; a Google Cloud project with the Gmail API and an OAuth desktop client |
| DIY 04 | A server (the one from DIY 01 works) and a push service for your phone |
| DIY 05 | A spreadsheet or a JSON file |

## 5. The three rules
1. Nothing posts, pays, sends or deletes without your explicit "yes".
2. Secrets are names on a list, never values in a chat, a log or a screenshot.
3. An unclear result is checked by a person, never retried by a robot.
