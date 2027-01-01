# Islas de cola convexa con separación arbitraria

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Usemos las definiciones de [Dos marcas por bloque](DOS_MARCAS_POR_BLOQUE.md), §1, abreviado DMB.
Fijemos $a\ge2$ entero y pongamos $b=2a-2$.
Llamemos regular al patrón de cuadrados de lado $a$.
En cada cuadrado regular se marca la esquina superior derecha.

**Teorema candidato a mano.**
Para cada entero $l>b$ hay un cuadrado de lado múltiplo de $a$ con marcas.
Sus triángulos iniciales son disjuntos y están dentro del cuadrado.
Su histograma $q$ satisface
$$
                      q_j=(l+1-j)_+\qquad (j>b).                     \tag{1}
$$
Las cuentas (1) dentro del cuadrado se conservan ante cualquier marcación adicional exterior.
Las edades menores pueden cambiar.
Puede insertarse en el patrón regular sin cambiar ese resultado.
Basta sustituir un cuadrado alineado con las piezas regulares.
También admite un margen regular adicional de cualquier espesor múltiplo de $a$.

En particular, fijemos $A>b$.
Sea $(y_j)_{j\ge A}$ una sucesión convexa de enteros no negativos con soporte finito.
Entonces podemos realizarla sumando los histogramas de estos cuadrados desde el índice $A$.
En efecto, para cada $l\ge A$ tomemos
$$
                  y_l-2y_{l+1}+y_{l+2}
$$
copias del cuadrado de (1).
La suma en cada índice da $y_j$ por telescopaje.
La cantidad de cuadrados es $y_A-y_{A+1}$.
Con soporte y cuentas acotados, bastan una cantidad y lados acotados.

## 2. El rectángulo central

Dividamos con resto
$$
                  l=2a-2+na+\rho,\qquad 0\le\rho<a.
$$
Tomemos el rectángulo de ancho $W=(n+1)a$ y alto $H=W+\rho$.
Usemos coordenadas desde cero.
Para $0\le i\le n$ escribamos $x_i=a-1+ia$.
Marquemos las celdas
$$
                  (x_i,l-x_i+ka),\qquad 0\le k\le i.
$$
La última de cada columna está en la fila $H-1$.
La primera tiene ordenada al menos $a-1$.
Los triángulos iniciales quedan dentro del rectángulo.
Son disjuntos por la separación $a$ entre columnas y dentro de cada columna.

Para la celda $(x,y)$ tomemos el menor $i$ con $x_i\ge x$.
El desplazamiento horizontal es a lo sumo $a-1$.
Si $y\ge l-x_i$, alcanzamos una marca de esa columna subiendo a lo sumo $a-1$.
Por tanto la edad no supera $b$.
Si $y<l-x_i$, alcanzamos su primera marca en $l-x-y$ pasos.
Todas las marcas tienen suma de coordenadas al menos $l$.
Así esta última distancia es exacta.

En consecuencia las celdas de edad mayor que $b$ son exactamente las que satisfacen
$$
                       x+y<l-b=na+\rho.
$$
Esta región está dentro del rectángulo porque $na+\rho<W\le H$.
En edad $j$ con $b<j\le l$ la diagonal $x+y=l-j$ aporta $l+1-j$ celdas.
No hay edades mayores que $l$.

## 3. Proteger el rectángulo

Tomemos $N$ de DMB1.
Elijamos un múltiplo $P$ de $a$ tal que $P\ge H+2(N+l)$.
Consideremos un cuadrado de lado $P$ con esquina inferior izquierda $(-m,-m)$.
Tomemos $m=N+l$.
Pongamos $X=P-m$, así que $X\ge H+m$.
El cuadrado se representa por $[-m,X)^2$ en coordenadas enteras.

Partamos el exterior del rectángulo central dentro del cuadrado en cuatro rectángulos.
La tabla da sus intervalos de coordenadas.

| Rectángulo | Abscisas | Ordenadas |
|---|---|---|
| Derecho | $[W,X)$ | $[0,X)$ |
| Superior | $[-m,W)$ | $[H,X)$ |
| Izquierdo | $[-m,0)$ | $[-m,H)$ |
| Inferior | $[0,X)$ | $[-m,0)$ |

Son disjuntos y todos sus lados alcanzan $N$.
Marquemos cada uno por DMB1, con edad máxima $b$ y triángulos iniciales internos disjuntos.
Esto también protege los lados cuando $W$ o $H$ son menores que $N$.

Desde el rectángulo central solo podemos alcanzar los rectángulos derecho y superior.
Una marca del derecho tiene suma de coordenadas al menos
$$
                         W+2a-2=l+a-\rho>l
$$
por sus triángulos internos.
En el superior, una marca alcanzable tiene abscisa no negativa.
Su ordenada es al menos $H+a-1=l+1$.
Tampoco hay atajos desde el rectángulo central hacia fuera del cuadrado.
En efecto, los cuatro márgenes hasta el borde miden al menos $N+l$.
Esto vale incluso marcando todas las celdas exteriores al cuadrado.
Por tanto se mantienen las edades de (1) al juntar las piezas.
En el exterior del rectángulo central no aparecen edades superiores a $b$.
Cada pieza conserva sus caminos internos y sus triángulos iniciales.
Lo mismo vale en cualquier margen regular alineado.
Esto demuestra el teorema. $\square$

## 4. Control auxiliar

La prueba es a mano.
El [programa](control_islas_de_cola_convexa.py) verifica las siguientes familias.

- Los 595 rectángulos centrales para $2\le a\le15$ y $2a-1\le l\le7a-2$.
- Cuadrados completos para $a\in\{3,4,6\}$ y $2a-1\le l\le5a-3$.
  En los cuatro rectángulos exteriores construimos directamente las particiones de DMB1.
  Elegimos márgenes que admitan esas particiones, sin requerir el umbral general de DMB1.
  Repetimos el cálculo marcando todo justo fuera de los bordes superior y derecho.
  Verificamos que las cuentas altas no cambian.
- Mil colas convexas con semilla fija para comprobar la inversión por segundas diferencias.

El [registro](islas_de_cola_convexa.log) incluye el área de los cuadrados completos.
Ejecutá con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B control_islas_de_cola_convexa.py
~~~
