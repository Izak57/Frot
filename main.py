from os import listdir
from datetime import datetime

from tabulate import tabulate
import subtitle


# CENTER => 540,960

Frot = r"""
    ______           __ 
   / ____/________  / /_
  / /_  / ___/ __ \/ __/
 / __/ / /  / /_/ / /_  
/_/   /_/   \____/\__/  

"""

log = lambda: f"[{datetime.now()}]"


def main():
    print(Frot , end="")

    ass_folder_content = listdir("Template/ASS")

    if not ass_folder_content:
        input(f"{log()} you must add at least 1 template to the template folder.")
        exit(1)

    table = [
        [str(index), str(value)]
        for index, value in enumerate(ass_folder_content)
    ]

    print(tabulate(tabular_data=table ,tablefmt="rounded_grid"), "\n")

    while True:
        template_iuser = input(f"{log()} Select a template -> ").strip()
        try:
            template_i = int(template_iuser)
        except ValueError:
            continue

        if 0 <= template_i < len(ass_folder_content):
            break

    ass_template_file = ass_folder_content[template_i]

    word_by_word = input(f"{log()} Word by word (Y/N) ? -> ") \
        .strip().upper() == "Y"

    while True:
        pos_input = input(f"{log()} Text Position (x,y) -> ").strip()
        try:
            x_str, y_str = pos_input.split(",", 1)
            x = int(float(x_str.strip()))
            y = int(float(y_str.strip()))
            break
        except Exception:
            continue

    video = None
    while not video: 
        video = input(f"{log()} Video -> ")

    subtitle.process_subtitle(video , ass_template_file, word_by_word, (x, y))

if __name__ == "__main__":
    main()
