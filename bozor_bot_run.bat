@echo off
title bozor_bot

:loop
python bot.py
timeout /t 10
goto loop