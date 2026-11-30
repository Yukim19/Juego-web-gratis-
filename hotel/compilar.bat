@echo off
rem Compila el proyecto en Windows y genera hotel.jar (requiere JDK 17+)
if exist out rmdir /s /q out
mkdir out
dir /s /b src\*.java > fuentes.txt
javac -encoding UTF-8 -d out @fuentes.txt
del fuentes.txt
echo Main-Class: principal.Main> out\manifest.txt
jar cfm hotel.jar out\manifest.txt -C out .
echo Compilado: hotel.jar
