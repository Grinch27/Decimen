@echo off
rem Pending: Confirm startup with Firefox 115 ESR x64 on the target Win7 SP1 PC.
rem Compatibility risk: Other Firefox builds may lack required APIs.
rem Follow-up: Check the camera's negotiated resolution on the target machine.
rem Potential optimization: Tune frame rate and QR size after the first transfer.
rem Verify: Quoted Unicode paths, an independent profile, and explicit Save.
setlocal EnableExtensions DisableDelayedExpansion
set "BUNDLE_DIR=%~dp0"
set "FIREFOX_EXE="

if not exist "%BUNDLE_DIR%app\decimen-receiver.html" goto :bad_zip
if not exist "%BUNDLE_DIR%profile\user.js" goto :bad_zip

if not "%~1"=="" (
    set "FIREFOX_EXE=%~f1"
    goto :check_firefox
)

if exist "%BUNDLE_DIR%browser\firefox.exe" set "FIREFOX_EXE=%BUNDLE_DIR%browser\firefox.exe"
if not defined FIREFOX_EXE if defined ProgramW6432 if exist "%ProgramW6432%\Mozilla Firefox\firefox.exe" set "FIREFOX_EXE=%ProgramW6432%\Mozilla Firefox\firefox.exe"
if not defined FIREFOX_EXE if defined ProgramFiles if exist "%ProgramFiles%\Mozilla Firefox\firefox.exe" set "FIREFOX_EXE=%ProgramFiles%\Mozilla Firefox\firefox.exe"
if not defined FIREFOX_EXE if defined LocalAppData if exist "%LocalAppData%\Mozilla Firefox\firefox.exe" set "FIREFOX_EXE=%LocalAppData%\Mozilla Firefox\firefox.exe"

:check_firefox
if not defined FIREFOX_EXE goto :missing_firefox
if not exist "%FIREFOX_EXE%" goto :missing_firefox
for %%F in ("%FIREFOX_EXE%") do (
    if /i not "%%~nxF"=="firefox.exe" goto :missing_firefox
    set "FIREFOX_DIR=%%~dpF"
)
if not exist "%FIREFOX_DIR%xul.dll" goto :missing_firefox
if not exist "%FIREFOX_DIR%omni.ja" goto :missing_firefox

if not exist "%BUNDLE_DIR%received\" (
    mkdir "%BUNDLE_DIR%received"
    if errorlevel 1 (
        echo ERROR: The received directory could not be created.
        goto :failed
    )
)

set "MOZ_CRASHREPORTER_DISABLE=1"
start "" /D "%FIREFOX_DIR%." "%FIREFOX_EXE%" -no-remote -profile "%BUNDLE_DIR%profile" -file "%BUNDLE_DIR%app\decimen-receiver.html"
if errorlevel 1 (
    echo ERROR: Firefox could not be started. See README.txt.
    goto :failed
)
exit /b 0

:bad_zip
echo ERROR: Extract the entire Decimen ZIP to a writable folder.
goto :failed

:missing_firefox
echo ERROR: Firefox 115 ESR x64 was not found or its files are incomplete.
echo Install the official offline package or specify the path to firefox.exe.
echo See README.txt.

:failed
pause
exit /b 1
