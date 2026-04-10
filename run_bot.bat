@echo off
title Bozor Bot
color 0A
echo ==========================================
echo   BOZOR BOT - Avtomatik qayta ishga tushish
echo ==========================================
echo.

:loop
echo [%date% %time%] Bot ishga tushmoqda...
python bot.py
echo.
echo [%date% %time%] Bot to'xtadi! 5 soniyadan so'ng qayta ishga tushadi...
timeout /t 5 /nobreak
echo.
goto loop
