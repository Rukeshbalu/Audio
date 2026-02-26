# 🎵 Apple Music YouTube Downloader

> An elegant, zero-configuration Python utility that extracts the highest quality audio from YouTube and effortlessly formats it for your Apple Music or iTunes library.

---

## 📑 Table of Contents
- [About the Project](#about-the-project)
- [Key Features](#-key-features)
- [Prerequisites](#-prerequisites)
- [Installation & Setup](#-installation--setup)
  - [Windows](#-windows)
  - [macOS / Linux](#-macos--linux)
- [Usage Guide](#-usage-guide)
- [How It Works](#-how-it-works)
- [Disclaimer](#-disclaimer)

---

## 📖 About the Project
**Apple Music YouTube Downloader** bridges the gap between YouTube and your local music library. Powered by `yt-dlp` and `ffmpeg`, it handles the complex process of audio extraction, transcoding, and metadata tagging in the background. The end result is a perfectly formatted `.m4a` file, complete with album artwork and integrated metadata, ready to drop straight into Apple Music.

---

## ✨ Key Features
- **Uncompromised Audio Quality:** Prioritizes native AAC streaming or performs high-quality transcoding to `256kbps AAC` (the standard for Apple Music), ensuring pristine sound quality.
- **Flawless Metadata Integration:** Automatically fetches the highest-resolution YouTube thumbnail and embeds it as Album Artwork. It also intelligently parses the video title into structured 'Artist' and 'Title' ID3 tags.
- **Mobile Streaming Optimization:** Utilizes FFmpeg's structural optimization (`-movflags +faststart`) to ensure smooth, zero-buffer streaming and seamless syncing from your computer to your iOS devices.
- **Zero Clutter Philosophy:** Built-in auto-cleanup sweeps away all temporary files (`.webp`, `.webm`, `.part`) after a successful download, leaving your directory spotless.
- **Portable FFmpeg Included:** Includes standard `.exe` binaries for `ffmpeg` and `ffprobe` right out of the box (for Windows)—no complex system path configuration required!

---

## 🛠 Prerequisites

Before running the script, ensure you have the following installed on your system:
- **[Python 3.7+](https://www.python.org/downloads/)**
- A properly configured Python Virtual Environment (`venv`) in the project directory containing required packages (like `yt-dlp`).

---

## 💻 Installation & Setup

To keep dependencies isolated and clean, this tool relies on a Python Virtual Environment. Please follow the instructions tailored to your operating system to activate it.

### 🪟 Windows

1. Open **PowerShell** or **Command Prompt** and navigate to your project directory.
2. *(Optional)* If PowerShell throws an "Execution Policies" security error, run this command to temporarily bypass it for the current session:
   ```powershell
   Set-ExecutionPolicy -ExecutionPolicy Bypass -Scope Process
   ```
3. Activate the virtual environment:
   ```powershell
   .\venv\Scripts\activate
   ```
   *Note: You will see `(venv)` appear at the beginning of your console prompt indicating it is active.*

### 🍎 macOS / Linux

1. Open your **Terminal** and navigate to the project directory.
2. Activate the virtual environment:
   ```bash
   source venv/bin/activate
   ```
   *Note: You will see `(venv)` appear at the beginning of your console prompt.*

---

## 🚀 Usage Guide

1. **Configure Your Song:**
   Open `apple_music_downloader.py` in your preferred code editor (e.g., VS Code, Notepad). Scroll to the bottom of the script and locate the `video_url` variable. Replace the placeholder with your desired YouTube link.

   ```python
   # =========================================================================
   # 👇 PASTE YOUR YOUTUBE URL BELOW 👇
   # =========================================================================
   video_url = "https://www.youtube.com/watch?v=YOUR_VIDEO_ID"
   ```

2. **Run the Downloader:**
   With your virtual environment activated `(venv)`, execute the script:
   ```bash
   python apple_music_downloader.py
   ```

3. **Enjoy Your Music:**
   The script will display the download progress. Upon success, you will find a pristine `.m4a` file in the same directory.
   - Simply **drag and drop** the file into your Apple Music or iTunes application.
   - Sync to your iPhone or iPad, and hit play!

---

## ⚙️ How It Works (Under the Hood)

When you execute the script, it orchestrates a specialized command pipeline using `yt-dlp`:
1. **Extraction:** Requests the `bestaudio` format prioritizing the `m4a` audio container.
2. **Post-Processing:** Triggers the local `ffmpeg` library to parse the track metadata (`%(artist)s - %(title)s`) and inject the high-res thumbnail (`--embed-thumbnail`).
3. **Restructuring:** Applies the `-movflags +faststart` flag to shift the *moov atom* to the beginning of the file layout, which is highly recommended for Apple's media players and streaming protocols.

---

## ⚠️ Disclaimer
This script is educational software intended for **personal use only**. Please respect copyright laws, intellectual property rights, and the terms of service of YouTube. Do not use this tool to pirate protected or licensed content. Support the artists!
