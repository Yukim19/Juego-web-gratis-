#!/usr/bin/env bash
# Ejecuta el sistema (compila primero si falta hotel.jar)
cd "$(dirname "$0")"
[ -f hotel.jar ] || ./compilar.sh
java -Dfile.encoding=UTF-8 -Dstdout.encoding=UTF-8 -jar hotel.jar "$@"
