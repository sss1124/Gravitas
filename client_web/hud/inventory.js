// client_web/hud/inventory.js

export function renderInventoryHUD(container, inventory) {
  if (!container) return;

  if (!inventory) {
    container.textContent = "Inventory: -";
    return;
  }

  const ore = inventory.ore ?? 0;
  const scrap = inventory.scrap ?? 0;

  container.textContent =
`Inventory:
  Ore: ${ore}
  Scrap: ${scrap}`;
}
