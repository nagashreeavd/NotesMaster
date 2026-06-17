import yt_dlp
import os
import glob

def generate_audio(video_url):
    output_path = "audio_download"
    os.makedirs(output_path, exist_ok=True)
    for f in glob.glob(f'{output_path}/audio.*'):
        os.remove(f)
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': f'{output_path}/audio.%(ext)s',
        'quiet': False,
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([video_url])
    files = glob.glob(f'{output_path}/audio.*')
    if not files:
        raise Exception("Audio download failed - no file found")
    return files[0]
