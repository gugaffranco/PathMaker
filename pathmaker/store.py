import json
from pathlib import Path

CONVERSATIONS_FOLDER = Path(__file__).parent.parent / "data" / "conversations"


def save_conversation(conversation_id, messages):
    """Write the messages of one conversation to a JSON file."""
    CONVERSATIONS_FOLDER.mkdir(parents=True, exist_ok=True)
    file_path = CONVERSATIONS_FOLDER / f"{conversation_id}.json"
    file_path.write_text(json.dumps(messages, ensure_ascii=False, indent=2), encoding="utf-8")


def load_conversation(conversation_id):
    """Read the messages of one conversation. Returns [] if it doesn't exist."""
    file_path = CONVERSATIONS_FOLDER / f"{conversation_id}.json"
    if not file_path.exists():
        return []
    return json.loads(file_path.read_text(encoding="utf-8"))


def list_conversations():
    """Return the ids of all saved conversations."""
    if not CONVERSATIONS_FOLDER.exists():
        return []
    return sorted(file.stem for file in CONVERSATIONS_FOLDER.glob("*.json"))