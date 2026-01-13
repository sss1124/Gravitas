// client_web/hud/status.js

const hud = document.getElementById("hud");

export function updateHUD(world) {
  if (!hud) return;

  const ship = world.ship || {};
  const inv = world.inventory || {};

  hud.textContent =
`Tick: ${world.tickSeq ?? "-"}
Dockable: ${world.canDock ? "YES" : "NO"}

Ship:
  HP: ${fmt(ship.hp)}/${fmt(ship.hpMax)}
  Energy: ${fmt(ship.energy)}/${fmt(ship.energyMax)}
  Docked: ${ship.docked ? "YES" : "NO"}

Inventory:
  Ore: ${inv.ore ?? 0}
  Scrap: ${inv.scrap ?? 0}`;
}

function fmt(v) {
  return typeof v === "number" ? v.toFixed(0) : "-";
}
