import subprocess

video = input("Video name (like movie.mp4): ")
start = input("Start time (like 00:00:10): ")
seconds = input("How many seconds? ")

look = (
    "split[a][b];"
    "[a]scale=1080:1920:force_original_aspect_ratio=increase,"
    "crop=1080:1920,boxblur=20[back];"
    "[b]scale=1080:-2[front];"
    "[back][front]overlay=(W-w)/2:(H-h)/2"
)

subprocess.run([
    "ffmpeg", "-y", "-ss", start, "-i", video, "-t", seconds,
    "-vf", look,
    "my_first_short.mp4"
])