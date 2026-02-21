@echo off
REM ملف لتشغيل نظام إدارة مستهلكات الطوارئ
cd /d %~dp0
python -m src.main
pause