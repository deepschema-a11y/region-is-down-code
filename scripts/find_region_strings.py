"""find_region_strings.py - list lines that pin a Region."""
import pathlib, re

PATTERN = re.compile(r"\b(us|eu|ap|ca|sa|me|af)-[a-z]+-\d\b")

def scan_text(text):
    return [(i, line.strip()) for i, line in enumerate(text.splitlines(), 1) if PATTERN.search(line)]

if __name__ == "__main__":
    for path in pathlib.Path(".").rglob("*"):
        if path.suffix in {".py", ".js", ".ts", ".yaml", ".yml", ".tf", ".json"} and path.is_file():
            for number, line in scan_text(path.read_text(errors="replace")):
                print(path, number, line[:90])
