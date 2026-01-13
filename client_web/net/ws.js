// client_web/net/ws.js

export function connectWS({
  url,
  protocolVersion,
  name,
  onState,
  onStatus,
  onError,
}) {
  let ws = null;
  let alive = false;

  function send(type, payload = {}) {
    if (!ws || ws.readyState !== WebSocket.OPEN) return;
    ws.send(JSON.stringify({ type, payload }));
  }

  function connect() {
    onStatus?.("connecting");
    ws = new WebSocket(url);

    ws.onopen = () => {
      alive = true;
      onStatus?.("open");
    };

    ws.onclose = () => {
      alive = false;
      onStatus?.("closed");
      setTimeout(connect, 800);
    };

    ws.onerror = () => {
      onStatus?.("error");
    };

    ws.onmessage = (ev) => {
      let msg;
      try {
        msg = JSON.parse(ev.data);
      } catch {
        return;
      }

      const t = msg.type;
      const p = msg.payload || {};

      // --- handshake ---
      if (t === "S_WELCOME") {
        send("C_HELLO", { protocolVersion });
        return;
      }
      if (t === "S_HELLO_OK") {
        send("C_JOIN", { name });
        return;
      }

      // --- state ---
      if (t === "S_STATE") {
        onState?.(p);
        return;
      }

      // --- errors ---
      if (t === "S_ERROR") {
        onError?.(p.code || "ERROR");
        return;
      }
    };
  }

  connect();

  return {
    send,
    isAlive: () => alive,
  };
}
