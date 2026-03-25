import yt_dlp
import os

def download_reels(file_path):
    if not os.path.exists(file_path):
        print(f"Error: {file_path} not found.")
        return

    # Configuration for yt-dlp
    ydl_opts = {
        'format': 'bestvideo+bestaudio/best', # Merge best video and audio
        'outtmpl': 'downloads/%(title)s_%(id)s.%(ext)s', # Save in 'downloads' folder
        'quiet': False,
        'no_warnings': True,
    }

    with open(file_path, 'r') as file:
        urls = [line.strip() for line in file if line.strip()]

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        for url in urls:
            try:
                print(f"Downloading: {url}")
                ydl.download([url])
            except Exception as e:
                print(f"Error downloading {url}: {e}")

if __name__ == "__main__":
    download_reels("reels.txt")