// client_web/hud/ship.js

export function renderShipHUD(container, ship) {
  if (!container) return;

  if (!ship) {
    container.textContent = "Ship: -";
    return;
  }

  const hp = fmt(ship.hp);
  const hpMax = fmt(ship.hpMax);
  const en = fmt(ship.energy);
  const enMax = fmt(ship.energyMax);

  const vx = typeof ship.vx === "number" ? ship.vx : 0;
  const vy = typeof ship.vy === "number" ? ship.vy : 0;
  const speed = Math.hypot(vx, vy);

  container.textContent =
`Ship:
  HP: ${hp}/${hpMax}
  Energy: ${en}/${enMax}
  Speed: ${speed.toFixed(1)}
  Docked: ${ship.docked ? "YES" : "NO"}`;
}

function fmt(v) {
  return typeof v === "number" ? v.toFixed(0) : "-";
}
