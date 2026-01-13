// client_web/input/keyboard.js

export function initKeyboard({
  sendInput,
  sendShoot,
  sendDock,
  sendUndock,
}) {
  const state = {
    thrust: 0,
    turn: 0,
    brake: false,
  };

  function update() {
    sendInput({
      thrust: state.thrust,
      turn: state.turn,
      brake: state.brake,
    });
  }

  window.addEventListener("keydown", (e) => {
    switch (e.code) {
      case "KeyW":
        state.thrust = 1;
        update();
        break;
      case "KeyS":
        state.thrust = -1;
        update();
        break;
      case "KeyA":
        state.turn = -1;
        update();
        break;
      case "KeyD":
        state.turn = 1;
        update();
        break;
      case "Space":
        state.brake = true;
        update();
        break;
      case "ControlLeft":
      case "ControlRight":
        sendShoot();
        break;
      case "KeyE":
        sendDock();
        break;
      case "KeyQ":
        sendUndock();
        break;
    }
  });

  window.addEventListener("keyup", (e) => {
    switch (e.code) {
      case "KeyW":
      case "KeyS":
        state.thrust = 0;
        update();
        break;
      case "KeyA":
      case "KeyD":
        state.turn = 0;
        update();
        break;
      case "Space":
        state.brake = false;
        update();
        break;
    }
  });
}
