import os
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent


PROMPT_DIR= PROJECT_ROOT / "prompts"

DEFAULT_WORKSPACE_DIR = PROJECT_ROOT / "workspace"


AGENT_NAME = "codeGPT"


MAX_MODEL_CALL_PER_RUN= (os.getenv("MAX_MODEL_CALL_PER_RUN") or 10)

MAX_READ_BYTES= int(os.getenv("MAX_READ_BYTES") or 1000000)


def isHumanInTheLoop() ->bool :
    return os.getenv("HUMAN_IN_THE_LOOP") in ["True", "true", "1"]


def getWorkspaceDir() -> Path:
    workspace_dir = os.getenv("WORKSPACE_DIR")
    if workspace_dir:
        return Path(workspace_dir).expanduser().resolve()
    return DEFAULT_WORKSPACE_DIR.resolve()

# info: expanduser() is used to expand the ~ to the user's home directory, and resolve() is used to get the absolute path (converts to path object).