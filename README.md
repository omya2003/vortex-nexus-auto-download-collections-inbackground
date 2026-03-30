# vortex-nexus-auto-download-collections-inbackground
ackground automation for Vortex and Nexus Mods. Skips "Slow Download" prompts invisibly using Playwright and Nexus No Wait++, allowing for uninterrupted gaming while downloading new mods

# 🚀 Ultimate Vortex & Nexus Background Automator

This simple python code provides a seamless, invisible automation pipeline for Nexus Mods. By combining the power of the **Nexus No Wait++** browser extension with a **Python Playwright** backend, you can download mods on the free tier without ever touching your mouse or losing focus from your game.

## ✨ Features
* **Full Automation:** Bypasses the Nexus 5-second timer and the Vortex "Slow Download" confirmation.
* **100% Background:** Uses Chrome DevTools Protocol (CDP). No mouse hijacking, no screen scraping, and no window focus stealing.
* **Game-Ready:** Play FPS or intensive games on your primary monitor while mods download silently on your secondary.

---

## 🛠️ Step 1: Browser Automation (Nexus No Wait++)

We use the excellent **Nexus No Wait++** extension to handle the website side of things. It automatically triggers the download process as soon as you land on a file page.

1. **Install the Extension:**
   * Visit the [Nexus No Wait++ GitHub Repository](https://github.com/torkelicious/nexus-no-wait-pp).
   * Follow their installation instructions (usually via **Tampermonkey** or as a standalone developer-mode extension).
2. **Verify:** Ensure the extension is active. It will now handle clicking "Slow Download" and bypassing the countdown timer on `nexusmods.com`.

---

## 🛠️ Step 2: Vortex Desktop Setup (The "Haystack")

To allow our Python script to talk to Vortex, we must enable its remote debugging port.

1. Locate your **Vortex shortcut** on your desktop.
2. Right-click -> **Properties**.
3. In the **Target** field, add this to the end (after a space):
   `--remote-debugging-port=9222`
   * *Example:* `"C:\Path\To\Vortex.exe" --remote-debugging-port=9222`
4. **Note:** Vortex must be launched via this shortcut for the automation to work.

---

## 🛠️ Step 3: Python Backend Installation

The Python script (`autoplaywright.py`) monitors Vortex and clicks the internal "Slow Download" button via the debugging port.

### Prerequisites
* [Python 3.8+](https://www.python.org/downloads/)
* Playwright Library

### Setup
1. Open your terminal in the project folder.
2. Install dependencies:
   ```bash
   pip install playwright
   playwright install chromium
