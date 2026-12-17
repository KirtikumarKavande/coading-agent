from langchain.tools import tool
from pathlib import Path
@tool
def replaceEscapeCharacters(input_string):
    """
    Replaces escape characters in the input string with their actual representations.
    
    Args:
        input_string (str): The string containing escape characters.

        """
    escape_sequences = {
        r'\n': '\n',
        r'\t': '\t',
        r'\\': '\\',
        r'\"': '\"',
        r"\'": "\'",
    }
    
    for seq, char in escape_sequences.items():
        input_string = input_string.replace(seq, char)
    
    return input_string



def replaceHTMLEntities(input_string):
    """
    Replaces HTML entities in the input string with their actual representations.
    
    Args:
        input_string (str): The string containing HTML entities.

    """

    html_entities = {
        '&amp;': '&',
        '&lt;': '<',
        '&gt;': '>',
        '&quot;': '"',
        '&#39;': "'",
    }
    
    for entity, char in html_entities.items():
        input_string = input_string.replace(entity, char)
    
    return input_string

markupFiles={".html", ".htm", ".xml", ".xhtml", ".svg"}
markdownFiles={".md", ".markdown", ".mdown", ".mkdn", ".mkd", ".mdwn", ".mdtxt", ".mdtext"}



def stripMarkdownFence(input_string: str) -> str:
    """Removes a ``` fence wrapped around the whole text."""
    text = input_string.strip()

    if not (text.startswith("```") and text.endswith("```")):
        return input_string                 # no fence, leave it alone

    lines = text.split("\n")
    if len(lines) < 2:
        return input_string                 # a one-line "```" is not a real fence

    return "\n".join(lines[1:-1])           # drop first and last line


def prepareFileContent(content: str, path: str) -> str:
    """Cleans content depending on the type of file it will be written to."""
    suffix = Path(path).suffix.lower()      # "docs/Readme.MD" -> ".md"

    if suffix in markupFiles:
        return replaceHTMLEntities(content)

    if suffix in markdownFiles:
        return stripMarkdownFence(content)

    return content                         


     