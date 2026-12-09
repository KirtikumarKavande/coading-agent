
from typing import Any

from langchain.messages import AIMessage, HumanMessage, SystemMessage, ToolMessage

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



def tool_last_message(messages)->str:
    for message in reversed(messages):
        if isinstance(message, ToolMessage):
            content=message.content
            return content if isinstance(content, str) else str(content)


def describe_message(message) ->str:
    role=type(message).__name__.replace("Message","").lower()
    content=message.content
    preview= content if isinstance(content, str) else str(content)
    preview=preview.replace("\n", "")
    extra=""

    if isinstance(message, AIMessage) and message.tool_calls:
        tool_names=",".join(tool_call.get("name") for tool_call in message.tool_calls)
        extra=f"toolNames={tool_names}"
    if isinstance(message, ToolMessage):
        extra=f"toolId={message.tool_call_id}"
    if isinstance(message, SystemMessage):
        extra="(system)"
    if isinstance(message, HumanMessage):
        extra="(human)"
    return f"{role}: {preview} {extra}"
        



