"""
What this script does: go to root path, create a file with filename: day_{day}.py on folder {year}
from utils/main_template.py template. Also creates an empty input_{day}.txt file

TIL: AoC has different inputs for different users. That's so cool.
"""

from pathlib import Path
PROJECT_ROOT = Path(__file__).resolve().parents[1] # returns: WindowsPath('ROOT/advent_of_code/')

def get_dirs(year: str):
    year_dir = PROJECT_ROOT / year
    input_dir = year_dir / "input"
    """
    parents=True: create any missing parent directories recursively. Without it, mkdir raises if a parent folder doesn't exist.
    exist_ok=True: do not raise an exception if the target directory already exists.
    """
    year_dir.mkdir(parents=True, exist_ok=True)
    input_dir.mkdir(parents=True, exist_ok=True)
    return year_dir, input_dir
    
def copy_template(year_dir: Path, year: str, day: str):
    template_path = PROJECT_ROOT / "utils" / "main_template.py"
    if not template_path.exists():
        print(f"Template not found at {template_path}. Please create a 'main_template.py' in /utils/.")
        return None
    
    target_path = year_dir / f"day_{day}.py"
    if target_path.exists():
        print(f"{target_path} already exists. Skipping python file write.")
        
    template_text = template_path.read_text(encoding="utf-8")
    target_path.write_text(template_text, encoding="utf-8")
    print(f"Created template in: {target_path}")
    return target_path

def create_input_file(input_dir: Path, day: str):
    target_path = input_dir / f"input_{day}.txt"
    if target_path.exists():
        print(f"{target_path} already exists. Skipping input write.")
        return target_path
    target_path.write_text("")
    print(f"Created input to {target_path}")
    return target_path

def main():
    print()
    print("Hey, this is a script that automatically creates advent of code templates.")
    print("What year and what day you're currently on? (format: <year> <day> eg. 2015 7):")
    print()
    try:
        s = input("$: ")
        print()
    except (KeyboardInterrupt, EOFError):
        print()
        print("Okay, bye!")
        return
    try:
        year, day = s.split()
    except ValueError:
        print("Wrong format. Format: <year> <day> eg. 2015 7")
        return
        
    year_dir, input_dir = get_dirs(year)
    copy_template(year_dir, year, day)    
    create_input_file(input_dir, day)

if __name__ == "__main__":
    main()
    