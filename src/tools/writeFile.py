
from tools.paths import is_path_blocked, resolve_work_path


def writeFile(path, content):
    """Writes content to a file at the specified path.

    Args:
        path (str): The path to the file where content will be written.
        content (str): The content to write to the file.

    Returns:
        str: A message indicating success or failure.
    """
    try:
        resolved_path = resolve_work_path(path)
        if is_path_blocked(resolved_path):
            return f"Error: Access to the path '{resolved_path}' is blocked."
        
        # Ensure the parent directory exists
        resolved_path.parent.mkdir(parents=True, exist_ok=True)
        
        # Write content to the file
        resolved_path.write_text(content, encoding='utf-8')
        return f"Successfully wrote to '{resolved_path}'."
    
    except FileNotFoundError:
        return f"Error: File '{path}' not found."
    except PermissionError as e:
        return f"Error writing to file '{path}': {e!s}"
    except Exception as e:
        return f"Error writing to file '{path}': {e!s}"