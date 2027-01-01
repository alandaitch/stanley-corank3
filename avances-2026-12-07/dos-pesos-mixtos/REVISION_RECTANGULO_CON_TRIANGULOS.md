# Revisión de Rectángulo con triángulos de edades grandes

30 de diciembre de 2026. Revisión independiente por otro agente de Codex (OpenAI).

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera vuelta

Revisé [Rectángulo con triángulos](RECTANGULO_CON_TRIANGULOS.md).
No encontré objeciones matemáticas a RTGE1 ni RTGE2.

**RTGE1.**
En la columna de destino el avance horizontal es a lo sumo $a-1$.
Por encima de la primera marca, el vertical también lo es.
Por debajo se llega a la diagonal de suma $w-2$.
La menor ordenada marcada es $R-1$.
Todas las marcas cumplen los márgenes inferiores y las separaciones pedidas.
Para la edad $j>b$ las abscisas posibles son los enteros desde cero hasta
$\min(u-1,w-2-j)$.
La cuenta es $J_w(j)-J_R(j)$, con cero para intervalos vacíos.

La cota $w>C$ da $u>N$.
Además $K-u-c\ge R_0-s-c>N$.
Las alturas y anchos de las zonas intermedias son múltiplos de $a$.
Las fases coinciden por la alineación superior y derecha de cada pieza.
Las secciones inferiores y el costado izquierdo admiten DMB1.
El costo de sus áreas es $O(K)$ porque $\sum_i w_i=O(K)$.
También lo es la suma de perímetros de las piezas recortadas.
El cruce entre franjas regulares evita cobrar un perímetro de ancho $K$ por cada índice.
Por ello la cobertura anunciada vale para cada paso fijo $P$.

En las abscisas $0\le x<u$ la diagonal $y=w-2a-x$ pertenece al rectángulo.
Cada marca de suma $w-2$ dista a lo sumo $b$ de esa diagonal.
Basta desplazarse en vertical.
Así ninguna se retira en los cuadrados reservados.
Una marca nueva dentro de la pieza, en la zona regular, tiene suma mayor.
Las de arriba tienen ordenada al menos $w-1$.
Las de la izquierda son inalcanzables desde la región distinguida.
Esto protege todas las edades altas incluso bajo sustituciones simultáneas.

**RTGE2.**
Usé TDFR1 como criterio previo.
Los cuadrados apartados por las nuevas fronteras cuestan $O_P(G)$ celdas.
Toda celda restante vecina de una zona excluida está cerca de alguna arista expuesta.
Basta un entorno de espesor fijo de esas aristas.
Una edad de fondo no excluida se conserva lejos de las sustituciones por su cota $k$.
Las edades excluidas se conservan por hipótesis, sin usar esa cota.
Los triángulos que justifican el cambio de las cuentas iniciales pertenecen a cuadrados completos.
Por tanto las cuentas y déficits se refieren solo a la parte no excluida.
Las fases distintas quedan separadas por los cuadrados apartados.
El número fijo de listas conserva el costo de contactos de TDFR1.
La corrección entera solo usa el error en la parte que se sigue midiendo.

## 2. Control independiente

Escribí y ejecuté el [programa](revision_rectangulo_con_triangulos/prueba.py) antes de leer el control del autor.
El [registro](revision_rectangulo_con_triangulos/prueba.log) contiene 22 tableros para $2\le a\le12$.
Usé $s=2a$, $R_0=6a$ y todos los residuos de $R_i$ módulo $a$.
Los rellenos concretos se teselan directamente con las piezas cortas de DMB1.
Esto permite ensayar el mecanismo con lados pequeños, sin proponer un umbral universal.

Hubo 6 783 924 celdas, entre ellas 2 221 221 excluidas en 187 regiones.
Comprobé las edades por recurrencia sobre los vecinos y la cuenta de cada región.
Probé pasos $2a,4a$ para las reservas, con 7337 cuadrados en total.
De ellos, 354 cruzaron límites de franjas.
Vacié las reservas y también ensayé marcar todas sus posiciones permitidas.
En este último caso saturé además la primera fila superior permitida.
Las edades de las regiones distinguidas quedaron intactas.
Estos cálculos acompañan RTGE1.
El argumento para RTGE2 es a mano.

Ejecutá desde esta carpeta con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B revision_rectangulo_con_triangulos/prueba.py | diff - revision_rectangulo_con_triangulos/prueba.log
~~~

## 3. Segunda vuelta

Releí el texto sin cambios y reproduje ambos registros.
El control del autor comprobó 14 tableros apilados y 815 634 celdas distinguidas.
Revisé nuevamente la protección en los extremos de los cortes y la pérdida por perímetros.
No quedaron observaciones.
