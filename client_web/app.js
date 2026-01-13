// client_web/app.js

import { connectWS } from "./net/ws.js";
import { initKeyboard } from "./input/keyboard.js";
import { initMouse } from "./input/mouse.js";
import { renderWorld } from "./render/world.js";
import { updateHUD } from "./hud/status.js";

// ---- DOM ----
const canvas = document.getElementById("game");
function resizeCanvas() {
  canvas.width = window.innerWidth;
  canvas.height = window.innerHeight;
}

window.addEventListener("resize", resizeCanvas);
resizeCanvas();

const ctx = canvas.getContext("2d");

// ---- CAMERA ----
const camera = {
  x: 0,
  y: 0,
  zoom: 1,
};

// ---- WORLD STATE ----
const world = {
  tickSeq: 0,
  canDock: false,
  planet: null,
  ship: null,
  meteors: [],
  bullets: [],
  inventory: {},
};

// ---- NETWORK ----
const net = connectWS({
  url: "ws://127.0.0.1:8000/ws",
  protocolVersion: 1,
  name: "Vadym",
  onState: (p) => {
    if (p.tickSeq != null) world.tickSeq = p.tickSeq;
    if (p.canDock != null) world.canDock = p.canDock;
    if (p.planet) world.planet = p.planet;
    if (p.ship) world.ship = p.ship;
    if (p.meteors) world.meteors = p.meteors;
    if (p.bullets) world.bullets = p.bullets;
    if (p.inventory) world.inventory = p.inventory;
  },
});

// ---- INPUT ----
initKeyboard({
  sendInput: (input) => net.send("C_INPUT", input),
  sendShoot: () => net.send("C_SHOOT", {}),
  sendDock: () => net.send("C_DOCK", {}),
  sendUndock: () => net.send("C_UNDOCK", {}),
});

initMouse({
  canvas,
  camera,
});

// ---- LOOP ----
function frame() {
  renderWorld(ctx, world, camera);
  updateHUD(world);
  requestAnimationFrame(frame);
}

requestAnimationFrame(frame);
