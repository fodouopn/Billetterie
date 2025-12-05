@echo off
echo Demarrage de l'application de billetterie...
echo.

REM Verifier si Python est installe
python --version >nul 2>&1
if errorlevel 1 (
    echo ERREUR: Python n'est pas installe ou pas dans le PATH
    pause
    exit /b 1
)

REM Verifier si les dependances sont installees
echo Verification des dependances...
pip show Flask >nul 2>&1
if errorlevel 1 (
    echo Installation des dependances...
    pip install -r requirements.txt
)

echo.
echo Demarrage du serveur...
echo L'application sera accessible sur http://localhost:5000
echo Appuyez sur Ctrl+C pour arreter
echo.

python backend/app.py

