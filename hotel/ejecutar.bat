@echo off
chcp 65001 > nul
if not exist hotel.jar call compilar.bat
java -Dfile.encoding=UTF-8 -Dstdout.encoding=UTF-8 -jar hotel.jar %*
