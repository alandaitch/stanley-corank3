# Revisión independiente del cubrimiento GP6

7 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto.

Se verificaron los **244.134 patrones** completos con seis puntos de R en posición general. Una pila de recta fija alcanza en 244.132 patrones por la condición suficiente. En los dos restantes se cubrió la cámara por la unión exacta de 10 y 33 pilas, respectivamente. El resultado admite anfitriones de peso hasta el menor peso exterior.

## Geometría y condición suficiente

Se ordenan los pesos de R de forma débil y se normaliza el menor a 1. Cada letra del patrón aloja pares disjuntos y designa una clase disponible en todas las contracciones. La enumeración vuelve a repartir los 15 pares entre anfitriones, recorriendo los pares en orden lexicográfico y asignando la siguiente letra al abrir un grupo.

En una transición con ventana `δ`, llamá `l` al borde izquierdo de una clase anterior, `h∈[0,1]` a la masa de su anfitrión y `t` a la masa exterior que aloja. Su núcleo prohibido para cortes posteriores es el intervalo abierto `(l,l+h+t−δ)`. Está vacío si `h+t≤δ`. Si `t+1>δ`, se busca una clase posterior cuyo borde izquierdo sea `≤l` y cuyo borde derecho sea `≥l+h+t−δ`. Con ese testigo el núcleo queda dentro de una sola clase posterior.

Para una clase anterior en la posición `u` y un testigo posterior en `v∈{u−1,u,u+1}`, sea `E` la diferencia de masa de fichas de los prefijos estrictos y `z` la masa de fichas en `v`. Basta `E≥max(0,v−u)` y `δ+z−t−E≥max(0,u−v)`. La contribución de los anfitriones a la diferencia de bordes izquierdos tiene signo desfavorable solo si `v>u`, con magnitud a lo sumo `v−u`. Para bordes derechos, el signo desfavorable corresponde a `u>v`, con magnitud a lo sumo `u−v`. Un mismo testigo sirve en todos los pesos donde se activa la condición.

[verificar.cpp](verificar.cpp) construye las contracciones desde las incidencias. Escribe cada diferencia como una función afín en `q_i=x_i−x_{i+1}≥0`. En posición general, si `δ≤t` según la etiqueta de peso, todos los `q_i` son libres. En caso contrario el disparador acota a menos de 1 la suma de un intervalo de `q_i`. Basta comprobar origen, vértices unitarios dentro del intervalo y rayos coordenados fuera. El cierre del dominio estricto tiene los mismos mínimos para funciones afines. El programa usa aritmética entera exacta y conserva los empates.

[verificar_dos.py](verificar_dos.py) comprueba las dos uniones de [dos.json](../rl6/dos.json) con aritmética lineal racional. Una escalera es unión de cajas con origen común. Cada esquina posterior no degenerada debe estar dominada por una esquina anterior. La fórmula busca un peso normalizado donde fallen todas las pilas disponibles. Ambas búsquedas dieron `unsat` con pesos de anfitriones en `[0,1]`. Las cajas con un lado de longitud cero son vacías.

Los anfitriones ausentes pueden modelarse con peso cero en un patrón completo. Al quitar sus copias de peso cero se omiten las clases vacías. Las cajas no vacías de cada contracción coinciden con las de la restricción. Los puntos libres pueden ponerse primeros en el orden de lugares. Sus clases son las mismas en todas las etapas y los lados de las cajas de anfitriones se desplazan por igual. Así se conserva el anidamiento con pesos libres arbitrarios.

## Reproducción

Usá `R` como raíz del repositorio, `W` como carpeta de certificados y `COLA` como ruta del programa de cola. El SHA-256 del archivo principal descomprimido es `e4fffada78ad712c5ee088d7c9d50f79d114123e6b338ac9d920bb68ed043460`.

```sh
mkdir -p "$W/revision6"
clang++ -std=c++17 -O2 -Wall -Wextra -Werror "$R/avances-2026-12-07/revision6/verificar.cpp" -o "$W/revision6/verificar"
xz -dc "$R/avances-2026-12-07/rl6/general.ok.xz" > "$W/revision6/gp6_universales.ok"
python3 "$COLA" --gb 1 --nombre revisar -- "$W/revision6/verificar" "$W/revision6/gp6_universales.ok" --adyacentes --parcial --faltantes "$W/revision6/gp6.faltantes" --tope 90
python3 "$COLA" --gb 1 --nombre revisar -- python3 -B "$R/avances-2026-12-07/revision6/verificar_dos.py" "$R/avances-2026-12-07/rl6/dos.json" --faltantes "$W/revision6/gp6.faltantes" --tope-total 210
```

Registros [gp6_universales.log](gp6_universales.log) y [gp6_uniones.log](gp6_uniones.log).
