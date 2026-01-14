# main.py
import subprocess
from fastapi import FastAPI, Request, UploadFile, File
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import shutil
import os
from datetime import datetime

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

os.makedirs("static", exist_ok=True)


def convert_to_mp4(input_path, output_path):
    """
    Converts video to high-quality MP4 using FFmpeg.
    -crf 18: High quality (lower is better, 0 is lossless, 18 is visually lossless)
    -preset slow: Better compression efficiency
    """
    command = [
        "ffmpeg",
        "-y",  # Overwrite output
        "-i",
        input_path,  # Input file
        "-c:v",
        "libx264",  # H.264 Video Codec
        "-crf",
        "18",  # Constant Rate Factor (Quality)
        "-preset",
        "slow",  # Compression speed
        "-c:a",
        "aac",  # AAC Audio Codec
        "-b:a",
        "192k",  # High Audio Bitrate
        output_path,
    ]
    subprocess.run(command, check=True)


@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/upload")
async def upload_video(file: UploadFile = File(...)):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    webm_filename = f"temp_{timestamp}.webm"
    mp4_filename = f"recording_{timestamp}.mp4"

    webm_path = os.path.join("static", webm_filename)
    mp4_path = os.path.join("static", mp4_filename)

    # 1. Save the raw WebM upload
    with open(webm_path, "wb+") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # 2. Convert to High Quality MP4
    try:
        print("Converting to High-Def MP4...")
        convert_to_mp4(webm_path, mp4_path)

        # Cleanup the raw webm file to save space
        os.remove(webm_path)

        return {"info": "Success", "url": mp4_path, "type": "mp4 (High Quality)"}
    except Exception as e:
        print(f"FFmpeg error: {e}")
        return {
            "error": "Conversion failed. Is FFmpeg installed?",
            "raw_file": webm_path,
        }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)
