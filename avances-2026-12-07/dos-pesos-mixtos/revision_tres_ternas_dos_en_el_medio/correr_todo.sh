#!/bin/bash
# Corre todos los modos de revisor.cpp y escribe registro.txt.
cd "$(dirname "$0")" || exit 1
out=registro.txt
: > "$out"
{
  echo "Registro del revisor independiente."
  echo "Nota: «La cima en tres ternas con dos parejas en el medio»."
  echo "Procesador: $(sysctl -n machdep.cpu.brand_string), $(sysctl -n hw.perflevel0.physicalcpu) núcleos de rendimiento y $(sysctl -n hw.perflevel1.physicalcpu) de eficiencia."
  echo "Compilador: $(clang++ --version | head -1)"
  echo ""
  echo "\$ clang++ -O2 -std=c++17 -pthread -o revisor revisor.cpp"
} >> "$out"
clang++ -O2 -std=c++17 -pthread -o revisor revisor.cpp >> "$out" 2>&1 || exit 1
TIMEFORMAT='[tiempo: procesador %U s de usuario y %S s de sistema; reloj %R s]'
run() {
  echo "" >> "$out"
  echo "\$ ./revisor $*" >> "$out"
  { time ./revisor "$@" >> "$out"; } 2>> "$out"
}
runf() {  # guarda además la salida en un archivo, para litfallas
  local f="$1"; shift
  echo "" >> "$out"
  echo "\$ ./revisor $* > $f" >> "$out"
  { time ./revisor "$@" > "$f"; } 2>> "$out.t"
  cat "$f" >> "$out"
  cat "$out.t" >> "$out"; rm -f "$out.t"
}
run valida 4
run previas 4 10
run casos 6 2 4
run casos 7 2 4
run casos 8 2 4
runf casos9.txt casos 9 2 4
runf casos10.txt casos 10 2 4
run casos 7 3 4
run casos 8 3 4
run c11b 4 1
run testigos 4
run propj
run ejemplos 4
run kpn 4
run huecos 4
run tres 6 2 1
run tres 7 2
run tres 7 3
run litfallas casos9.txt 9 4
run litfallas casos10.txt 10 4
echo "" >> "$out"
echo "Fin del registro." >> "$out"
