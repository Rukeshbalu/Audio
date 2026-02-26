# 🎵 Apple Music YouTube Downloader

Welcome to the **Apple Music YouTube Downloader!** This Python utility uses `yt-dlp` and `ffmpeg` to securely grab the absolute highest quality audio from any YouTube video and magically transform it into a perfectly formatted `.m4a` file, completely ready to drop straight into your Apple Music (or iTunes) library.

It handles all the heavy lifting in the background so you don't have to!

---

## ✨ Features
- **Uncompromised Quality:** Prioritizes native AAC streaming or aggressively transcodes OPUS/WebM to `256kbps` AAC to ensure you hear every detail.
- **Flawless Metadata:** Automatically embeds the highest-resolution YouTube thumbnail as gorgeous Album Artwork, and parses the YouTube video title to neatly fill in the 'Artist' and 'Title' text fields.
- **Mobile Streaming Optimization:** Uses a "secret sauce" FFmpeg flag (`-movflags +faststart`) to physically restructure the final file. This prevents lag and buffering when syncing or streaming the song from your Mac to your iPhone.
- **Zero Clutter:** Scans your folder automatically after downloading to silently delete any ugly temporary `.webp`, `.jpg`, or `.webm` files.

---

## 🛠 Prerequisites & Installation Setup

To run this tool, you need to use the Python "Virtual Environment" we created, which keeps all your downloads isolated and safe!

### 🪟 Windows Instructions
Windows requires a quick security bypass to allow our environment to run. Don't worry, this is safe!

1. Open **PowerShell** or **Command Prompt** and navigate to this folder.
2. If PowerShell throws an error blocking the script, run this command to temporarily bypass the execution policy for just this window:
   ```powershell
   Set-ExecutionPolicy -ExecutionPolicy Bypass -Scope Process
   ```
3. Enter the virtual environment by running:
   ```powershell
   .\venv\Scripts\activate
   ```
   *(You should see a `(venv)` label pop up in your console!)*

### 🍎 macOS (Terminal) Instructions
Mac makes this extremely simple.

1. Open **Terminal** and navigate to this folder.
2. Enter the virtual environment by running:
   ```bash
   source venv/bin/activate
   ```

---

## 🚀 How to Use It

1. **Add Your YouTube Music Link:**
   Open `apple_music_downloader.py` in your text editor. Scroll all the way to the very bottom until you see a variable named `video_url`. Replace the placeholder link with the song you actually want!

   ```python
   # =========================================================================
   # 👇 PASTE YOUR YOUTUBE URL BELOW 👇
   # =========================================================================
   video_url = "https://youtu.be/iAtoZar5W58?si=RuXSOcDe4vmHodki"
   ```

2. **Run The Engine:**
   Make sure you followed the setup steps and that your virtual environment `(venv)` is active. Then, unleash the script:
   ```bash
   python apple_music_downloader.py
   ```

3. **Enjoy!**
   The script will start downloading, crunching, and cleaning. Once it says **🎉 Success**, you will see your brand new `.m4a` file appear right in this folder. Simply drag it into Apple Music, sync your phone, and hit play!
