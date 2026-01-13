// client_web/render/meteors.js

export function drawMeteors(ctx, meteors) {
  if (!Array.isArray(meteors)) return;

  ctx.save();
  ctx.strokeStyle = "#8a7";
  ctx.fillStyle = "#463";
  ctx.lineWidth = 1.5;

  for (const m of meteors) {
    const r = m.r ?? 12;

    ctx.beginPath();
    ctx.arc(m.x, m.y, r, 0, Math.PI * 2);
    ctx.fill();
    ctx.stroke();
  }

  ctx.restore();
}
