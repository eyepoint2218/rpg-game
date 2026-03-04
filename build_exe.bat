@echo off
setlocal

python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m PyInstaller --onefile --name text_rpg rpg_game.py

echo.
echo Build complete. EXE path:
echo dist\text_rpg.exe
pause
