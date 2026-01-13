// client_web/render/bullets.js

export function drawBullets(ctx, bullets) {
  if (!Array.isArray(bullets)) return;

  ctx.save();
  ctx.fillStyle = "#ffb";
  ctx.strokeStyle = "#ffd";
  ctx.lineWidth = 1;

  for (const b of bullets) {
    const r = b.r ?? 2;

    ctx.beginPath();
    ctx.arc(b.x, b.y, r, 0, Math.PI * 2);
    ctx.fill();
  }

  ctx.restore();
}
