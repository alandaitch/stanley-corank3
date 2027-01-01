# Salto de dos entre exteriores para centros de peso par

31 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
Prueba candidata a mano de SCEX1.
SCEX2 usa también resultados asistidos por cómputo.
No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado

Sea $c\ge10$ par, $P=c+2$, $L=c+4$, $A\ge P$.

**Teorema candidato SCEX1.** La terna $A,P,L$ satisface la hipótesis del cono
de [Ampliar las edades](AMPLIAR_EDADES_EN_TIRAS.md), AETE1.
La separación es $c$ y la edad máxima es $c+\max(A,L)-2$.

**Corolario candidato SCEX2.** Tomemos una recta en una simplificación ponderada de rango tres sin lazos.
Supongamos que hay dos exteriores de pesos $P,L$.
Bastan suficientes centros de peso $c$ para realizar el vector $h$ de independencia
del dual como una O-sucesión pura.
El umbral depende solo de $c$ y de la masa exterior.
Los demás pesos son arbitrarios.

Para hasta cinco exteriores sirve [Cinco exteriores](../RESULTADO.md#1-conjetura-a-literal-hasta-cinco-exteriores).
Supongamos al menos seis exteriores.
Si solo dos pesos superan $c$, comparten grupo en una lista como máximo.
Apliquemos [Sectores](SECTORES_CON_EXTERIORES_GRANDES.md), SEG1.
Si aparece $c+1$, usemos [Cruce de tres columnas](CRUCE_DE_TRES_COLUMNAS.md), CTRCX2.
En otro caso podemos elegir un tercer peso exterior $A\ge P$.
Apliquemos SCEX1 y AETE1.

## 2. Alternancia

Seguimos [Vecinos](VECINOS_A_DISTANCIA_DOS.md), VADD1, y [Dos unidades más](DOS_MAS.md), DMAS.
Cada fase se toma módulo $c$. Escribimos $[i]=1+z+\cdots+z^{i-1}$ y $R_i=[i][c]$.
Tomemos un funcional $w$ no positivo en los cambios del cono.
Por DMAS1 todos los intercambios permitidos valen cero.
En $A,P,L$ se pueden ajustar las fases conservando suma y número de impares.
Trasladar los caminos de $L,P,L$ es válido como en VADD1.
Ahora $[L]-[P]=z^P[2]$.
Restando montos consecutivos en $F_{PL}=0$ se obtienen sumas constantes de dos coeficientes consecutivos.
Así los coeficientes desde $c+2$ hasta $2c+2$ son de período dos.
Tras quitar área quedan alternados, de valor $Z(-1)^i$ en grado $i$.
En histogramas de grado a lo sumo $2c+2$ con separación $c$, el funcional queda
$$
 w(Q)=M Q_0+X(Q_c-cQ_0)+Y(Q_{c+1}-cQ_0)+Z Q(-1).
$$
Se tiene $w(R_P)=w(R_L)=M$ pues $c$ es par.
Se reservan los términos de $A$ hasta descontar las referencias.

## 3. Bloques

Como en VADD1, §3, en ancho terminal $D$ usemos $(a,y),(D,H)$.
Su histograma es $[D][H]+(1-z^{D+H-a-y})[a][y]$.
Como $a+y\ge D$, queda protegida la base.
Para las tablas usamos $[u](-1)=u\bmod 2$.
El coeficiente de grado $i$ de $[u][v]$ es
$\max(0,\min(i+1,u,v,u+v-1-i))$.
Descontemos $(H/c)M$ para calcular el error.

| $D$ | $a$ | $y$ | $H$ | Valor |
|---|---|---|---|---|
| $L$ | $c+2$ | $c$ | $2c-2$ | $2M/c$ |
| $P$ | $c$ | $c+3$ | $2c+1$ | $-M/c$ |
| $P$ | $c+1$ | $c$ | $2c-1$ | $M/c-Y$ |
| $P$ | $c$ | $c$ | $2c-2$ | $2M/c-X-2Y$ |

En los cuatro casos la separación es $c$ y la edad máxima a lo sumo $2c+2$.
El valor en $-1$ de cada histograma es cero.
Agreguemos el cuadrado terminal de lado $P$, con valor del error $-2M/c+X+2Y$.
Repetimos por separado cada paso $c$ veces intercalando ordinarias.
Así $M=0$, $Y\ge0$ y $X+2Y=0$.

## 4. Cómo regresar pese a la paridad

El segundo bloque puede usarse en la columna central.
Basta que la primera altura ordinaria derecha sobre la base sea $c$ o $c-1$,
pues $L+c-1\ge2c+1$.
El paso aumenta la suma en uno sin coste y cambia solo la paridad central.
Desde cualquier suma y cantidad de impares, podemos elegir qué paridad cambiar,
siempre que esté presente.
En efecto, elijamos el orden de las paridades y cualquier fase central de la paridad elegida.
La fase derecha igual a la central o una unidad menor permite ambas paridades.
La primera queda determinada por la suma y tiene la paridad faltante.
DMAS2 permite llegar allí.

Así se completa cualquier paso hasta sus fases iniciales.
Para regresar de suma $S'$ a $S$ elijamos $N\ge3$ congruente con $S-S'$ módulo $c$.
En el camino $0,1,2,3$ de cantidades de impares, la distancia entre los dos estados
es a lo sumo tres y tiene la paridad de $N$.
Se completan los pasos sobrantes con idas y vueltas. Al final usemos DMAS2.
Por tanto cada nuevo paso admisible tendrá error de valor no positivo.

## 5. Tres cruces

Usemos las bases, cimas y marcas del §4 de VADD1, cambiando $L$ y los parámetros.
En cada fila se cumple $d<L\le d+c$, donde en II se usa $c\ge9$.
En III se agrega la marca central $(c,2c-1)$ de la segunda construcción de VADD1.

| Paso | $r$ | $H$ | $d$ | $h$ | $V_c-cV_0$ | $V_{c+1}-cV_0$ | $V(-1)$ |
|---|---|---|---|---|---|---|---|
| I | 3 | $c+6$ | $c$ | 3 | 1 | 2 | 2 |
| II | 3 | $c+5$ | $c-5$ | 5 | -1 | -2 | -2 |
| III | $c-1$ | $3c-3$ | $c-3$ | $c-1$ | -3 | -5 | -2 |

Para I y II el histograma central es
$$
 Q=[3][c]+z^d[P-3][h]+[P-3][H-h]+z^{P-3}[3][H-c].
$$
En efecto la primera marca usa las tres primeras abscisas hasta $c$.
La diagonal sirve las restantes hasta $h$ porque $d+h\le H$.
Las otras celdas usan la esquina.
Para III sigue valiendo la fórmula de VADD1 sin cambios.
La esquina derecha se alejó una unidad. No cambia los destinos del centro.
En III la diagonal tiene suma $3c-2$.
La marca adicional tiene suma $3c-1$.
En II tenemos $d+h=c$ y $d+c=2c-5\ge L$.
Las bases están protegidas por $c+r\ge P$ y $d+c\ge L$.
Los contactos superiores son los mismos de VADD1.
Se tiene edad máxima central a lo sumo $2c+2$ por los productos anteriores.
La diagonal derecha tiene histograma $[L]([c]+[d])$.

Pongamos $V=Q+[P]([d]-[r])$ y $U_i=[i]-(i/c)[c]$.
Como en VADD1 el error es
$$
 V+([P]-[A])U_r+([L]-[P])U_d-\frac{H+d-r}{c} R_P .
$$
Su valor es $w(V)$ por DMAS1 y $M=0$.
En las tres filas $V_i=(i+1)V_0$ para $i<c$, con $V_0=2,2,3$ respectivamente.
Esto da separación para el paso completo al sumar los demás términos de VADD1, §4.
Los dos primeros valores de la tabla dan $2Z\le0$ y $-2Z\le0$.
Entonces III da $-3X-5Y=Y\le0$.
Quedan $X=Y=Z=M=0$. Para ampliar al ancho $A$ usemos VADD1, §5.
Reemplacemos $E_{c,2c+1}$ por $E_{c,2c+2}$.
Se mantienen $P+L>J$ para $c\le J<2c$ y
$A+P+L\ge\max(A,L)+2c+2$.
Así se anulan también las edades altas por AETE, §3.
La separación de conos da SCEX1. $\square$

## 6. Límite de este argumento

Con $c$ impar hay que sustituir $Q(-1)$ por $Q(-1)-Q_0$ en la normalización.
Las dos primeras construcciones dejan de dar signos opuestos.
Para buscar un signo positivo sirve explorar un período de ancho $P+L=2c+6$.
Hay un ejemplo de orden cinco, útil solo como dato.
Con altura periódica 11 y ancho 16, las cinco marcas son
$(16,0),(15,5),(12,10),(10,7),(7,3)$.
El valor $Q(-1)-Q_0$ es uno. El control lo verifica.
La búsqueda auxiliar de seis marcas se interrumpió por su coste.
Este ensayo no implica ninguna imposibilidad.

## 7. Control auxiliar

El [programa](control_salto_dos.py) contrasta las tablas por distancias a las marcas.
Reproducí el [registro](salto_dos.log) con Python 3.12 y aserciones activas.

~~~sh
python3 -B control_salto_dos.py | diff - salto_dos.log
~~~
