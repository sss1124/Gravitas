// client_web/render/world.js

import { drawShip } from "./ship.js";
import { drawMeteors } from "./meteors.js";
import { drawBullets } from "./bullets.js";

export function renderWorld(ctx, world, camera) {
  const w = ctx.canvas.width;
  const h = ctx.canvas.height;

  ctx.clearRect(0, 0, w, h);

  ctx.save();

  // === CAMERA TRANSFORM (ОДИН РАЗ) ===
  ctx.translate(w / 2, h / 2);
  ctx.scale(camera.zoom, camera.zoom);
  ctx.translate(-camera.x, -camera.y);

  // --- background grid ---
  drawGrid(ctx);

  // --- planet ---
  if (world.planet) {
    const p = world.planet;
    ctx.beginPath();
    ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
    ctx.strokeStyle = "#334";
    ctx.lineWidth = 2;
    ctx.stroke();
  }

  // --- entities ---
  drawMeteors(ctx, world.meteors);
  drawBullets(ctx, world.bullets);

  if (world.ship) {
    drawShip(ctx, world.ship);
  }

  ctx.restore();
}

// ===== helpers =====

function drawGrid(ctx) {
  const size = 100;
  const half = 2000;

  ctx.strokeStyle = "#0f1320";
  ctx.lineWidth = 1;

  for (let x = -half; x <= half; x += size) {
    ctx.beginPath();
    ctx.moveTo(x, -half);
    ctx.lineTo(x, half);
    ctx.stroke();
  }

  for (let y = -half; y <= half; y += size) {
    ctx.beginPath();
    ctx.moveTo(-half, y);
    ctx.lineTo(half, y);
    ctx.stroke();
  }
}
