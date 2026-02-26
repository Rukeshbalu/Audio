import subprocess
import os
import glob
import sys

# ------------------------------------------------------------------------------
# 🎶 Apple Music YouTube Downloader
# This script downloads audio from a YouTube video and formats it perfectly
# for your Apple Music library (iTunes, iOS).
# ------------------------------------------------------------------------------

# Safety Check: Did we activate our virtual environment?
try:
    import yt_dlp
except ImportError:
    print("❌ Oops! The required 'yt-dlp' package is missing.")
    print("\nIt looks like you might be running the default Python instead of the virtual environment.")
    print("\n👉 To fix this, run the script using the virtual environment command:")
    print(r"    .\venv\Scripts\python apple_music_downloader.py")
    print("\nOr, activate the virtual environment first:")
    print(r"    .\venv\Scripts\activate")
    print("    python apple_music_downloader.py")
    sys.exit(1)

def download_for_apple_music(url: str):
    """
    Downloads audio perfectly optimized for Apple devices.
    - Grabs the highest quality audio (256kbps+).
    - Ensures it becomes an .m4a file (native AAC).
    - Embeds the YouTube thumbnail as the album cover.
    - Adds Magic Apple flags (-movflags +faststart) for instant playback.
    """
    
    print(f"\n🚀 Starting download process for:\n🔗 {url}\n")
    
    # These are the instructions we send to yt-dlp under the hood
    cmd = [
        # Use the Python engine from our virtual environment
        sys.executable, "-m", "yt_dlp",
        
        # 1. Audio Quality: Get the best available audio unconditionally
        "-f", "bestaudio",
        
        # 2. Format: Extract it and wrap it in the Apple-friendly 'm4a' container
        "--extract-audio",
        "--audio-format", "m4a",
        "--audio-quality", "256K",
        
        # 3. Artwork: Grab the highest resolution thumbnail and embed it!
        "--embed-thumbnail",
        "--embed-metadata",
        
        # 4. We downloaded FFmpeg directly! Tell yt-dlp to look in this folder.
        "--ffmpeg-location", ".",
        
        # 5. Make it look nice in Apple Music (Artist - Title)
        "--parse-metadata", "title:%(artist)s - %(title)s",
        
        # 6. Secret Sauce: Optimize the file header for lag-free mobile playback
        "--postprocessor-args", "ffmpeg:-movflags +faststart",
        
        # 7. Keep the file name clean (Title of Video.m4a)
        "-o", "%(title)s.%(ext)s",
        
        # Finally, the video link you provided!
        url
    ]
    
    try:
        # Run the yt-dlp command we built above!
        subprocess.run(cmd, check=True)
        print("\n✨ Download and formatting complete!")
        print("🧹 Cleaning up temporary downloads...")
        
    except subprocess.CalledProcessError as e:
        print(f"\n❌ [Error] Process failed. Exit code: {e.returncode}")
        return
        
    # Strict Cleanup: We only want the perfect .m4a file, so we delete any messy leftovers
    exts_to_cleanup = ["*.jpg", "*.webp", "*.part", "*.webm", "*.opus", "*.ytdl"]
    cleaned_count = 0
    
    for ext in exts_to_cleanup:
        # Look for files matching the messy extensions
        for file in glob.glob(ext):
            try:
                os.remove(file)
                cleaned_count += 1
            except OSError as e:
                print(f"⚠️ Warning: Could not remove {file} - {e}")
                
    if cleaned_count > 0:
        print(f"♻️ Removed {cleaned_count} temporary files.")
        
    print("\n🎉 Success: Your optimized .m4a file is ready for your Apple Music library!\n")

if __name__ == "__main__":
    # =========================================================================
    # 👇 PASTE YOUR YOUTUBE URL BELOW 👇
    # =========================================================================
    video_url = "https://www.youtube.com/watch?v=YOUR_VIDEO_ID"
    
    if video_url and video_url != "https://www.youtube.com/watch?v=YOUR_VIDEO_ID":
        download_for_apple_music(video_url)
    else:
        print("\n🛑 Hold up! You need to add a YouTube link first.")
        print("Please open 'apple_music_downloader.py' in a text editor.")
        print("Scroll to the bottom, and replace 'YOUR_VIDEO_ID' with your link!\n")
