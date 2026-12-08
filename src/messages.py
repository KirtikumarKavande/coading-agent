
from typing import Any
from langchain.schema import AIMessage

def user_input(userPrompt:str)-> dict[str,str]:
    return {"role": "user", "content": userPrompt}


def last_message(messages:list[Any]) ->str:
    for message in reversed(messages):
        if not isinstance(message, AIMessage):
            continue
        if getattr(message, "tool_calls", None):
            continue
        content=message.content
        if isinstance(content, str):
            return content
        if isinstance(content,list):
            parts=[block.get("text","") for block in content if isinstance(block, dict) and block.get("type")=="text"]
            return "\n".join(part for part in parts if part)
    return ""