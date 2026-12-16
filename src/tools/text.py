from langchain.tools import tool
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