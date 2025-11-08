from pathlib import Path

FOLDER = Path("input")
FILE_PREFIX = "input_"
PY_PREFIX = "day_"


def _get_current_day() -> str:
    import inspect, os, re
    # walk the call stack and find a caller file named like "day_<n>.py"
    # HAS TO BE CALLED FROM /year/ FOLDER.
    for frame in inspect.stack()[1:]:
        fname = os.path.basename(frame.filename)
        m = re.match(rf"{re.escape(PY_PREFIX)}0*([0-9]+)\.py$", fname)
        if m:
            return str(int(m.group(1)))

def _get_pathname() -> Path:
    day = _get_current_day()
    return FOLDER / f"{FILE_PREFIX}{day}.txt"

def get_puzzle_string() -> str:
    return _get_pathname().read_text(encoding="utf-8")

def get_puzzle_list() -> list[str]:
    return _get_pathname().read_text(encoding="utf-8").splitlines()