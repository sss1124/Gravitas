// client_web/utils/dom.js

export function $(selector, root = document) {
  return root.querySelector(selector);
}

export function $all(selector, root = document) {
  return Array.from(root.querySelectorAll(selector));
}

export function setText(el, text) {
  if (!el) return;
  el.textContent = text ?? "";
}

export function setHTML(el, html) {
  if (!el) return;
  el.innerHTML = html ?? "";
}

export function show(el) {
  if (!el) return;
  el.style.display = "";
}

export function hide(el) {
  if (!el) return;
  el.style.display = "none";
}

export function toggle(el, visible) {
  if (!el) return;
  el.style.display = visible ? "" : "none";
}

export function on(el, event, handler, options) {
  if (!el) return () => {};
  el.addEventListener(event, handler, options);
  return () => el.removeEventListener(event, handler, options);
}
