import json
import os
from pathlib import Path

from langchain.tools import tool

from ..config.config import getWorkspaceDir
from tools.paths import is_path_blocked, resolve_work_path


@tool
def listFiles(directoryPath: str = ".") -> str:
    """Lists files and folders inside a directory of the workspace.

    Args:
        directoryPath: Directory to list, relative to the workspace.

    Returns:
        A JSON list of paths relative to the workspace. Folders end with "/".
    """
    try:
        workspaceDir = Path(getWorkspaceDir()).resolve()
        basePath = resolve_work_path(directoryPath)      
    except (ValueError, FileNotFoundError) as e:
        return f"Error: {e!s}"

    if not basePath.is_dir():
        return f"Error: '{directoryPath}' is not a directory."

    result: list[str] = []

    for root, dirs, files in os.walk(basePath):
        rootPath = Path(root)
        relativeRoot = rootPath.relative_to(workspaceDir)

        # edit in place so os.walk never enters blocked folders
        dirs[:] = sorted(d for d in dirs if not is_path_blocked(str(rootPath / d)))

        for dir_name in dirs:
            result.append(f"{(relativeRoot / dir_name).as_posix()}/")
        for file_name in sorted(files):
            if not is_path_blocked(str(rootPath / file_name)):
                result.append((relativeRoot / file_name).as_posix())

    return json.dumps(result)