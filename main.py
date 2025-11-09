import subtitle
from datetime import datetime
from os import listdir
from typing import cast , List
from tabulate import tabulate

# CENTER => 540,960

Frot = r"""
    ______           __ 
   / ____/________  / /_
  / /_  / ___/ __ \/ __/
 / __/ / /  / /_/ / /_  
/_/   /_/   \____/\__/  
                        
"""

def main() :
    print(Frot , end="")

    ass_folder_content = cast(List , listdir("Template\\ASS"))

    if not ass_folder_content :
        input(f"[{datetime.now()}] you must add at least 1 template to the template folder.")
        exit(0)

    table = cast(List , [])

    for index,value in enumerate(ass_folder_content) :
        table.append([f"{index}", f"{value}"])

    print(tabulate(tabular_data=table ,tablefmt="rounded_grid") , "\n")

    while True:
        user = input(f"[{datetime.now()}] Select a template -> ").strip()
        try:
            choice = int(user)
        except ValueError:
            continue
        if 0 <= choice < len(ass_folder_content):
            break

    word_by_word = input(f"[{datetime.now()}] Word by word (Y/N) ? -> ").strip().upper()

    if word_by_word == "Y" : 
        word = True
    else :
        word = False
    
    while True:
        pos_input = input(f"[{datetime.now()}] Text Position (x,y) -> ").strip()
        try:
            x_str, y_str = [p.strip() for p in pos_input.split(",", 1)]
            x = int(float(x_str))
            y = int(float(y_str))
            position = (x, y)
            break
        except Exception:
            continue

    video = cast(str , input(f"[{datetime.now()}] Video -> "))

    while not video : 
        video = cast(str , input(f"[{datetime.now()}] Video -> "))

    subtitle.process_subtitle(video , ass_folder_content[choice], word , position)

main()
