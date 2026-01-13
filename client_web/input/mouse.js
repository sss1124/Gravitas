// client_web/input/mouse.js

export function initMouse({
  canvas,
  camera,
}) {
  let dragging = false;
  let lastX = 0;
  let lastY = 0;

  // --- DRAG ---
  canvas.addEventListener("mousedown", (e) => {
    dragging = true;
    lastX = e.clientX;
    lastY = e.clientY;
  });

  window.addEventListener("mouseup", () => {
    dragging = false;
  });

  window.addEventListener("mousemove", (e) => {
    if (!dragging) return;

    const dx = e.clientX - lastX;
    const dy = e.clientY - lastY;

    camera.x -= dx / camera.zoom;
    camera.y -= dy / camera.zoom;

    lastX = e.clientX;
    lastY = e.clientY;
  });

  // --- ZOOM ---
  canvas.addEventListener("wheel", (e) => {
    e.preventDefault();

    const zoomFactor = 1.1;
    if (e.deltaY < 0) {
      camera.zoom *= zoomFactor;
    } else {
      camera.zoom /= zoomFactor;
    }

    camera.zoom = Math.max(0.2, Math.min(camera.zoom, 4.0));
  }, { passive: false });
}
