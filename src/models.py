from dataclasses import dataclass
import os

from langchain_groq import ChatGroq


@dataclass
class Provider:
    name: str
    env_var: str
    is_free: bool
    base_url: str | None
    model: str


providers = [
    Provider(
        name="groq",
        env_var="GROQ_API_KEY",
        is_free=False,
        base_url=None,
        model="openai/gpt-oss-120b",
    )
]

def selectProviders():
    for provider in providers:
        if os.getenv(provider.env_var):
            return provider
    raise RuntimeError("No provider found. Please set the appropriate environment variable for a provider.")



def chat_model() -> tuple[ChatGroq, Provider]:
    provider=selectProviders()
    kwargs:dict={
        "model": provider.model,
        "base_url": provider.base_url,
        "api_key": os.getenv(provider.env_var)
    }
    return ChatGroq(**kwargs), provider