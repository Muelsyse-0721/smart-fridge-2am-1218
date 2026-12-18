"""The smart fridge reports to the family group chat at 2 AM."""

from pathlib import Path

GROUP_CHAT_POST = (
    "Family update, 2 AM: fourth visit, same cheese, no new food "
    "has spawned — the leftovers have started taking bets."
)


def post_update() -> None:
    assert len(GROUP_CHAT_POST) <= 180, "short enough for the chat"
    chat = Path("/output/entry.txt")
    chat.parent.mkdir(parents=True, exist_ok=True)
    chat.write_text(GROUP_CHAT_POST + "\n", encoding="utf-8")


if __name__ == "__main__":
    post_update()
