import whisper
import subprocess
from os import path, makedirs
from datetime import datetime
from typing import List, Dict, Any, cast

def check_path(dir_folder: str) -> None:
    if not path.exists(dir_folder):
        makedirs(dir_folder)

def to_ass_time(seconds: float) -> str:
    h = int(seconds // 3600)
    m = int((seconds % 3600) // 60)
    s = int(seconds % 60)
    cs = int((seconds * 100) % 100)
    return f"{h}:{m:02d}:{s:02d}.{cs:02d}"

def process_subtitle(video_name: str, ass_template_file: str, word_by_word: bool , text_position : tuple) -> None:

    output_dirs = cast(List[str] , ["videos", "font"])  # Yeah , crazy system ik

    with open(f"Template\\ASS\\{ass_template_file}", 'r', encoding="utf-8") as f:
        start_ASS = cast(str , f.read())

    for key in output_dirs:
        check_path(f"output\\{key}")

    model = whisper.load_model("medium")

    result= cast(Dict[str, Any], model.transcribe(video_name, word_timestamps=True))
    lines = cast(List[str] , [])

    for segment in cast(List[Dict[str, Any]], result["segments"]):

        if word_by_word:

            words = cast(List[Dict[str, Any]], segment["words"])
            i = 0
            while i < len(words):
                current_text = str(words[i]["word"])
                
                if current_text.startswith("'") and i > 0:
                    prev_text = str(words[i-1]["word"])
                    current_text = prev_text + current_text
                    start = to_ass_time(float(words[i-1]["start"]))
                    end = to_ass_time(float(words[i]["end"]))

                else:
                    start = to_ass_time(float(words[i]["start"]))
                    end = to_ass_time(float(words[i]["end"]))

                dialogue_time = f"Dialogue: 0,{start},{end},Default,,0,0,0,,"
                dialogue_text = fr"{{\an5\pos({text_position[0]},{text_position[1]})\fscx5\fscy5\t(0,80,\fscx120\fscy120)\t(80,150,\fscx90\fscy90)\t(150,240,\fscx100\fscy100)}}{current_text}"
                
                lines.append(dialogue_time + dialogue_text)
                i += 1
            
        
        else:
            start = to_ass_time(float(segment["start"]))
            end = to_ass_time(float(segment["end"]))

            to_add = str(segment["text"])

            dialogue_time = str(f"Dialogue: 0,{start},{end},Default,,0,0,0,,")
            dialogue_text = str(fr"{{\an5\pos({text_position[0]},{text_position[1]})\fscx5\fscy5\t(0,80,\fscx120\fscy120)\t(80,150,\fscx90\fscy90)\t(150,240,\fscx100\fscy100)}}{to_add}")
                
            lines.append(dialogue_time + dialogue_text)

    file_name = f"output_{int(datetime.timestamp(datetime.now()))}.ass"

    with open(f"output\\{output_dirs[1]}\\{file_name}", "w", encoding="utf-8") as f:
        f.write(start_ASS + "\n".join(lines))

    subprocess.run([
        "ffmpeg", "-i", video_name,
        "-vf", f"ass=output/font/{file_name}",
        "-c:a", "copy", f"output/videos/final_video_{int(datetime.timestamp(datetime.now()))}.mp4"
    ])