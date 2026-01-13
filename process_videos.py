# Convert the videos to mp3
import os
import subprocess

# Full path to FFmpeg
ffmpeg_path = r"C:\Program Files (x86)\ffmpeg\bin\ffmpeg.exe"

# Folder containing videos
video_folder = "videos"
audio_folder = "audios"

os.makedirs(audio_folder, exist_ok=True)
files = os.listdir(video_folder)

for file in files:
    if not file.lower().endswith((".mp4", ".mov", ".mkv")):
        continue  # skip non-video files

    # Extract tutorial number and file name safely
    try:
        tutorial_number = file.split("(")[0].split("#")[1]
    except IndexError:
        tutorial_number = "00"
    file_name = file.split("__")[0]

    input_path = os.path.join(video_folder, file)
    output_path = os.path.join(audio_folder, f"{tutorial_number}_{file_name}.mp3")

    # Run FFmpeg
    subprocess.run([
        ffmpeg_path,
        "-y",  # overwrite if exists
        "-i", input_path,
        "-vn",  # no video
        "-ab", "192k",  # audio bitrate
        "-ar", "44100",  # audio sample rate
        output_path
    ], check=True)

print("✅ All videos converted to MP3 successfully!")

