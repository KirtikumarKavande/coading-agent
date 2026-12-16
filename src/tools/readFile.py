from langchain.tools import tool

from tools.paths import is_path_blocked, resolve_work_path
@tool
def ReadFile(filePath: str) -> str:
    """Reads UTF-8 file from current working directory 
    
    Args: filePath (str): Path to the file to read, relative to the current working directory.
    
    """
    try:
        resolved_path = resolve_work_path(filePath)
        if is_path_blocked(resolved_path):
            return f"Error: Access to the path '{resolved_path}' is blocked."
    except FileNotFoundError:
        return f"Error: File '{filePath}' not found."

    try:
        resolved_path.read_text(encoding='utf-8')
    except FileNotFoundError as e:
        return f"Error reading file '{filePath}': {e !s}"
    except PermissionError as e:
        return f"Error reading file '{filePath}': {e !s}"
    except Exception as e:
        return f"Error reading file '{filePath}': {e!s}"

