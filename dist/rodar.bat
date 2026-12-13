@echo off
REM RotaVerde - atalho de execucao (Windows)
REM Deixe as variaveis vazias para abrir em MODO DEMONSTRACAO (H2 em memoria).
REM Para usar o Neon: URL no formato jdbc:postgresql://ep-xxxx.neon.tech/neondb?sslmode=require

set ROTAVERDE_DB_URL=
set ROTAVERDE_DB_USER=
set ROTAVERDE_DB_PASSWORD=

java -version >nul 2>&1
if errorlevel 1 (
  echo Java nao encontrado. Instale o JDK 21 em https://adoptium.net
  pause
  exit /b 1
)

java -jar "%~dp0rotaverde-1.0.0.jar"
if errorlevel 1 pause
