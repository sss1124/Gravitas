# server/protocol/pack.py
import json
from typing import Any, Dict


def pack(msg_type: str, payload: Dict[str, Any] | None = None) -> str:
    """
    Унифицированная упаковка сообщений сервера → клиента.
    Всегда возвращает JSON-строку.
    """
    return json.dumps(
        {
            "type": msg_type,
            "payload": payload or {},
        },
        ensure_ascii=False,
        separators=(",", ":"),
    )
