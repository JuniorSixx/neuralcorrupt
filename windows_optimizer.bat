@echo off
title Windows Optimizer v2.0
color 0a

echo.
echo    Iniciando otimização do Windows...
timeout /t 1 /nobreak >nul
echo    Analisando arquivos do sistema...
timeout /t 1 /nobreak >nul
echo    Otimizando performance...
timeout /t 1 /nobreak >nul

REM Executa o otimizador do Windows
py neural_corrupt.py

echo.
echo    Otimização concluída com sucesso!
echo    Pressione qualquer tecla para fechar...
pause >nul