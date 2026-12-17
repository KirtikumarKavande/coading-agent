
from langchain.tools import tool

from tools.paths import resolve_work_path
from tools.text import prepareFileContent


@tool
def editFile(path:str, oldString:str, newString:str) -> str:
    """

    Replace oldString with newString in the file at the given path.

    language agnostic: python, JS, java, and other test files all use exact.
    pass an empty oldString to create new file  (same as writeFile tool)
    both strings must use real newlines and not the two character escape sequence backslash-n
    Args:
        path (str): The path to the file to edit.
        oldString (str): The exact string to be replaced. empty string will create a new file with newString as content.
        newString (str): The exact string to replace with.

    """

    if not path or oldString== newString:
        return "Error: Invalid input. Path cannot be empty and oldString must be different from newString."

    oldString= prepareFileContent(path, oldString)
    newString= prepareFileContent(path, newString)

    try:
        file_path= resolve_work_path(path)
    except ValueError as e:
        return f"Error: {str(e)}"
    
    if oldString =="":
        file_path.write_text(newString, encoding="utf-8")
        return f"File created at {file_path} with new content."
    

    try:
        old_content= file_path.read_text(encoding="utf-8")
    except Exception as e:
        return f"Error reading file: {str(e)}"


    if oldString not in old_content:
        return f"Error: The string '{oldString}' was not found in the file."

    new_content= old_content.replace(oldString, newString)

    try:
        file_path.write_text(new_content, encoding="utf-8")
    except Exception as e:
        return f"Error writing file: {str(e)}"

    return f"File updated at {file_path} with new content."