// client_web/utils/math.js

export function clamp(x, min, max) {
  return x < min ? min : x > max ? max : x;
}

export function lerp(a, b, t) {
  return a + (b - a) * t;
}

export function dist2(x1, y1, x2, y2) {
  const dx = x1 - x2;
  const dy = y1 - y2;
  return dx * dx + dy * dy;
}

export function length(x, y) {
  return Math.hypot(x, y);
}

export function normalize(x, y) {
  const l = Math.hypot(x, y);
  if (l === 0) return [0, 0];
  return [x / l, y / l];
}

export function angleToVec(angle) {
  return [Math.cos(angle), Math.sin(angle)];
}

export function vecToAngle(x, y) {
  return Math.atan2(y, x);
}
