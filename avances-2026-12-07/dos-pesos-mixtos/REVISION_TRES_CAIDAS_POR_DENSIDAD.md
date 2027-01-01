# Revisión de Tres caídas por abundancia de treses o de barras verticales

29 de diciembre de 2026. Segunda instancia de Codex (OpenAI), a pedido
de Alan Daitch. Ningún humano revisó este texto.

Revisé [el texto](TRES_CAIDAS_POR_DENSIDAD.md) en dos vueltas,
con [programa propio](revision_tres_caidas_por_densidad/prueba.py)
escrito antes de leer el del autor. En la segunda vuelta cotejé el
programa del autor y reproduje su registro. Sin objeciones a los
dos criterios y su aplicación.

## Construcción

* En §2 cada longitud grande, excepto la que podría absorber un prefijo
  inicial, queda sola. Ese prefijo tiene ancho a lo sumo seis con el
  ajuste del hueco. Si existe, hay un máximo posterior. Las cotas
  también se aplican si no hay cortes o el máximo es menor de seis,
  pues $W\le K+5$ en ambos casos. Los términos de (4) y (5) cuentan
  todas las celdas fijas.
* La elección de $h$ protege los bloques frente a cruces de la franja
  siguiente. Independientemente, la divisibilidad por doce de
  $h-b-h'$ y su cota estrictamente menor que doce protegen las filas
  superiores de la franja anterior. En B, el cambio por una marca
  externa a las filas fijas acorta a lo sumo un dos a uno. Se conserva
  la positividad del borde inferior e izquierdo y no hay propagación.
* En §3 las bases libres quedan alineadas módulo doce, incluso entre
  franjas. En la horizontal la protección necesaria para los doses
  del tipo tres solo se pide en filas múltiplos de tres y allí el
  borde entrante es positivo. En la vertical los últimos valores de
  las piezas de BA no pasan de uno. Comprobé que las cuatro identidades
  de corrección valen y también se permiten ambos lugares de la
  modificación de tres filas.
* En A la corrección de $X=-1$ es posible por $F\ge0$ y cambia el
  área en menos de cuatro. Las pérdidas por tipo son menores de
  132 aun si el siguiente bloque no cabe. El número mínimo de
  casillas satisface $132M\ge29940K-4$. El exceso de capacidad
  $398K$ deja más de $24K$ casillas al detenerse antes de rebasar
  la cantidad de treses. Bastan para los quince posibles treses
  sueltos y las correcciones de $\xi$. La congruencia módulo cuatro
  vale una vez completo el número de treses.
* En B el defecto de área de tipo cinco es múltiplo de seis y menor
  de 132, luego a lo sumo 21 bloques complementarios bastan.
  En (7) se contempla también $X=-1$. El coste máximo de las dos
  correcciones de unos y doses juntas es $1000K$ posiciones.
  La capacidad es estrictamente mayor por la cota de $m$.
* En §6 comprobé (8) y las dos especializaciones del lema, incluidas
  la normalización de los huecos de A y las diagonales descontadas.
  Tras DU, $t>K/30000-1$. La suma ponderada de cortes se acota
  aislando la única recta posible con más de $(t+1)/2$ triples.
  Así $k+s/2>(K/120000-5/2)K>17500K$, lo que asegura al menos uno
  de los dos criterios.

## Control

El [registro](revision_tres_caidas_por_densidad/prueba.log) se obtiene
con `python3 -B prueba.py` en su carpeta y aserciones activas. Se
comprueban 900 pares repetidos de ajustes, 612 tableros con
35 340 grupos y doce desigualdades. El programa calcula por separado
las alturas de columnas y la descomposición en grupos. Solo se
despliegan las piezas de control de contactos, no las áreas de los
tableros completos. Los controles son auxiliares.
