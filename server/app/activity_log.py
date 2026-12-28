import re
from pathlib import Path

LINE_PATTERN = re.compile(
    r"(?P<time>.+?) \| (?P<user>\S+) \| (?P<method>[A-Z]+) \| (?P<path>.+) \| (?P<status>\d{3})"
)


class ActivityLog:
    def __init__(self, path):
        self.path = Path(path)

    def __iter__(self):
        if not self.path.exists():
            return
        with open(self.path, encoding="utf-8") as file:
            for line in file:
                match = LINE_PATTERN.fullmatch(line.strip())
                if match:
                    yield match.groupdict()

    def __len__(self):
        return sum(1 for _ in self)