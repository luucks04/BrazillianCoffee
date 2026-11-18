@echo off
setlocal
cd /d "%~dp0"
if not exist ".local-server" mkdir ".local-server"
echo Inicio: %DATE% %TIME%> ".local-server\github-send.log"
echo Brazillian Coffee - envio para github.com/luucks04/BrazillianCoffee
echo.

where git >nul 2>&1
if errorlevel 1 goto no_git

git rev-parse --git-dir >nul 2>&1
if errorlevel 1 goto no_repository

set "COFFEE_BRANCH="
for /f "delims=" %%B in ('git symbolic-ref --short HEAD 2^>nul') do set "COFFEE_BRANCH=%%B"
if not "%COFFEE_BRANCH%"=="main" goto wrong_branch

set "COFFEE_REMOTE="
for /f "delims=" %%R in ('git remote get-url origin 2^>nul') do set "COFFEE_REMOTE=%%R"
if not defined COFFEE_REMOTE goto add_remote
if not "%COFFEE_REMOTE%"=="https://github.com/luucks04/BrazillianCoffee.git" goto wrong_remote
goto prepare

:add_remote
echo A configurar o destino...>> ".local-server\github-send.log"
git remote add origin https://github.com/luucks04/BrazillianCoffee.git
if errorlevel 1 goto failed

:prepare
echo A preparar os ficheiros...>> ".local-server\github-send.log"
echo A preparar o projeto...
git add -- .
if errorlevel 1 goto failed
git diff --cached --quiet
if errorlevel 2 goto failed
if errorlevel 1 goto commit
goto push

:commit
echo A criar o commit...>> ".local-server\github-send.log"
git commit -m "Adiciona site Brazillian Coffee"
if errorlevel 1 goto failed

:push
echo A enviar para o GitHub...>> ".local-server\github-send.log"
echo A enviar para o GitHub...
git push -u origin main
if errorlevel 1 goto failed
echo.
echo Projeto enviado: https://github.com/luucks04/BrazillianCoffee
echo Envio concluido.>> ".local-server\github-send.log"
pause
exit /b 0

:no_git
echo O Git nao esta disponivel neste terminal.
goto failed

:no_repository
echo Esta pasta nao contem o repositorio Git preparado. Abre o ficheiro na pasta original BrazillianCoffee.
goto failed

:wrong_branch
echo A branch atual nao e main. O envio foi interrompido para preservar o teu trabalho.
goto failed

:wrong_remote
echo O destino origin ja aponta para outro repositorio. Nao foi alterado.
goto failed

:failed
echo Interrompido com erro em %DATE% %TIME%.>> ".local-server\github-send.log"
echo.
echo O envio nao ficou concluido. Copia a mensagem de erro apresentada acima.
echo Este ficheiro nao faz envios forcados nem apaga o historico do GitHub.
pause
exit /b 1
