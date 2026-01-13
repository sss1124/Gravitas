@echo off
REM === ROOT ===

REM ---------- SERVER ----------
mkdir server
mkdir server\protocol
mkdir server\state
mkdir server\tick
mkdir server\handlers
mkdir server\systems
mkdir server\utils
mkdir server\config

type nul > server\main.py

REM protocol
type nul > server\protocol\__init__.py
type nul > server\protocol\types.py
type nul > server\protocol\pack.py

REM state
type nul > server\state\__init__.py
type nul > server\state\ctx.py
type nul > server\state\factory.py
type nul > server\state\snapshot.py

REM tick
type nul > server\tick\__init__.py
type nul > server\tick\loop.py
type nul > server\tick\control.py

REM handlers
type nul > server\handlers\__init__.py
type nul > server\handlers\router.py
type nul > server\handlers\hello.py
type nul > server\handlers\join.py
type nul > server\handlers\input.py
type nul > server\handlers\dock.py
type nul > server\handlers\combat.py

REM systems
type nul > server\systems\__init__.py
type nul > server\systems\movement.py
type nul > server\systems\combat.py
type nul > server\systems\docking.py
type nul > server\systems\spawn.py
type nul > server\systems\economy.py

REM utils
type nul > server\utils\__init__.py
type nul > server\utils\math.py
type nul > server\utils\time.py

REM config
type nul > server\config\__init__.py
type nul > server\config\constants.py


REM ---------- CLIENT ----------
mkdir client_web
mkdir client_web\net
mkdir client_web\input
mkdir client_web\render
mkdir client_web\hud
mkdir client_web\utils

type nul > client_web\index.html
type nul > client_web\app.js

REM net
type nul > client_web\net\ws.js

REM input
type nul > client_web\input\keyboard.js
type nul > client_web\input\mouse.js

REM render
type nul > client_web\render\world.js
type nul > client_web\render\ship.js
type nul > client_web\render\meteors.js
type nul > client_web\render\bullets.js

REM hud
type nul > client_web\hud\status.js
type nul > client_web\hud\ship.js
type nul > client_web\hud\inventory.js

REM utils
type nul > client_web\utils\math.js
type nul > client_web\utils\dom.js

echo.
echo === STRUCTURE CREATED SUCCESSFULLY ===
pause
