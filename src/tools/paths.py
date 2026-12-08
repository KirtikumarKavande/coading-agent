
from fnmatch import fnmatch
from pathlib import Path

from src.config.config import getWorkspaceDir

BLOCKED_PATHS_PATTERN=[
    ".env",
    "__pycache__",
    "*.pyc",
    ".git"
]



def normalize_path(path:str)->str:
    normalized=Path(path).resolve().as_posix()
    if normalized.startswith('./'):
        normalized=normalized[2:]
    return normalized
# info: as_posix() is used to convert the path object to a string with forward slashes, which is the standard for file paths in Python.


def is_path_blocked(path:str)->bool:
    normalized=normalize_path(path)
    return any(fnmatch(normalized, pattern) for pattern in BLOCKED_PATHS_PATTERN)

def resolve_work_path(path:str)->str:
    workDir=getWorkspaceDir()
    workDir.mkdir(parents=True, exist_ok=True)
    candidate=(workDir / path).resolve()
    try:
        candidate.relative_to(workDir)
    except ValueError:
        raise ValueError(f"Path {candidate} is outside of the workspace directory {workDir}")
    return candidate
