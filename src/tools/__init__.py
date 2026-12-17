


from tools import listFiles
from tools.editFile import editFile
from tools.readFile import ReadFile
from tools.writeFile import writeFile


ALL_TOOLS=[
    writeFile,
    editFile,
    ReadFile,
    listFiles
]

def tool_catalog()-> list[dict[str,str]]:
    """Name + Description for all tools"""
    return [{
        "name": tool.name,
        "description": tool.description

     } for tool in ALL_TOOLS]            