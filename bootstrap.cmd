@echo off
setlocal
set PYTHON_BIN=%PYTHON_BIN%
if "%PYTHON_BIN%"=="" set PYTHON_BIN=python
set VENV_DIR=%VENV_DIR%
if "%VENV_DIR%"=="" set VENV_DIR=.venv
set DEPS_MODE=%DEPS_MODE%
if "%DEPS_MODE%"=="" set DEPS_MODE=vendor

if not exist "%VENV_DIR%\Scripts\python.exe" (
  %PYTHON_BIN% -m venv %VENV_DIR%
)
call "%VENV_DIR%\Scripts\activate.bat"
python -m pip install -U pip
pip install -e ".[dev]"

if /I "%DEPS_MODE%"=="pypi" (
  python tools\install_deps.py --mode pypi
  exit /b 0
)

if not exist vendor mkdir vendor
git clone --depth 1 --branch v2.1.0 https://github.com/FusionComputingLab/freegsnke vendor\freegsnke 1>nul 2>nul
if errorlevel 1 git clone --depth 1 https://github.com/FusionComputingLab/freegsnke vendor\freegsnke
git clone --depth 1 --branch v0.0.3 https://github.com/tokamak-energy/gsfit vendor\gsfit 1>nul 2>nul
if errorlevel 1 git clone --depth 1 https://github.com/tokamak-energy/gsfit vendor\gsfit
git clone --depth 1 --branch v0.1.0-rollback https://github.com/tokamak-energy/rtgsfit vendor\rtgsfit 1>nul 2>nul
if errorlevel 1 git clone --depth 1 https://github.com/tokamak-energy/rtgsfit vendor\rtgsfit

python tools\install_deps.py --mode vendor
