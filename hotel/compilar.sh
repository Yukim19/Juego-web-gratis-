#!/usr/bin/env bash
# Compila el proyecto y genera hotel.jar (requiere JDK 17+)
set -e
cd "$(dirname "$0")"
rm -rf out && mkdir out
javac -encoding UTF-8 -d out $(find src -name '*.java')
printf 'Main-Class: principal.Main\n' > out/manifest.txt
jar cfm hotel.jar out/manifest.txt -C out .
echo "Compilado: hotel.jar"
