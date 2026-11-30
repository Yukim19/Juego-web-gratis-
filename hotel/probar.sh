#!/usr/bin/env bash
# Compila fuentes + pruebas y ejecuta las pruebas JUnit
set -e
cd "$(dirname "$0")"
rm -rf out && mkdir out
javac -encoding UTF-8 -cp lib/junit-console.jar -d out $(find src test -name '*.java')
java -Dfile.encoding=UTF-8 -Dstdout.encoding=UTF-8 -jar lib/junit-console.jar execute -cp out --scan-classpath out --disable-banner --details=tree --disable-ansi-colors
