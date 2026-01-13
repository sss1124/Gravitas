# server/handlers/hello.py
from server.protocol.pack import pack
from server.protocol.types import PROTOCOL_VERSION


async def handle_hello(ws, ctx, payload):
    if payload.get("protocolVersion") != PROTOCOL_VERSION:
        await ws.send_text(pack("S_ERROR", {
            "code": "BAD_PROTOCOL",
            "serverProtocol": PROTOCOL_VERSION,
        }))
        return

    await ws.send_text(pack("S_HELLO_OK", {
        "protocolVersion": PROTOCOL_VERSION,
    }))
