from collections import defaultdict, deque
class ConversationMemory:
    def __init__(self, max_messages: int = 12):
        self._history: dict[str, deque] = defaultdict(
            lambda: deque(maxlen=max_messages)
        )

    def add(self, conversation_id: str, role: str, content: str) -> None:
        self._history[conversation_id].append({"role": role, "content": content})

    def get(self, conversation_id: str) -> list[dict]:
        return list(self._history.get(conversation_id, []))

    def clear(self, conversation_id: str) -> None:
        self._history.pop(conversation_id, None)


conversation_memory = ConversationMemory()
