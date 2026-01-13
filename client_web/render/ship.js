// client_web/render/ship.js

export function drawShip(ctx, ship) {
  const { x, y, rot, docked } = ship;

  ctx.save();
  ctx.translate(x, y);
  ctx.rotate(rot);

  // корпус
  ctx.beginPath();
  ctx.moveTo(14, 0);
  ctx.lineTo(-10, -8);
  ctx.lineTo(-6, 0);
  ctx.lineTo(-10, 8);
  ctx.closePath();

  ctx.fillStyle = docked ? "#3a6" : "#6cf";
  ctx.strokeStyle = "#9ff";
  ctx.lineWidth = 1.5;
  ctx.fill();
  ctx.stroke();

  // сопло
  ctx.beginPath();
  ctx.moveTo(-10, -4);
  ctx.lineTo(-16, 0);
  ctx.lineTo(-10, 4);
  ctx.strokeStyle = "#48a";
  ctx.stroke();

  ctx.restore();
}
