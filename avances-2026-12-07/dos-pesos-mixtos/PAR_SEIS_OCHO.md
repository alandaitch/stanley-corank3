# Salto de dos con centros de peso seis u ocho

31 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
Prueba candidata a mano de PSEX1.
PSEX2 usa también resultados asistidos por cómputo.
No hay prueba general. Ningún humano revisó este texto.

## 1. Resultados

Sean $P=c+2$ y $L=c+4$.

**Teorema candidato PSEX1.** Para $c=6,8$ y cualquier $A\ge P$,
la terna $A,P,L$ satisface la hipótesis del cono
de [Ampliar las edades](AMPLIAR_EDADES_EN_TIRAS.md), AETE1.
La separación es $c$ y la edad máxima es $c+\max(A,L)-2$.

**Corolario candidato PSEX2.** Tomemos una recta en una simplificación ponderada de rango tres sin lazos.
Sea $c\ge2$ par y supongamos que hay dos exteriores de pesos $P,L$.
Bastan suficientes centros de peso $c$ para realizar el vector $h$ de independencia
del dual como una O-sucesión pura.
El umbral depende solo de $c$ y de la masa exterior.
Los demás pesos quedan libres.

Para $c=2,4$ usamos [Catorce caídas](CATORCE_CAIDAS.md), §3.
Para $c\ge10$ sirve [Salto de dos en pares](SALTO_DE_DOS_EN_PARES.md), SCEX2.
En los dos casos restantes repetimos la deducción de SCEX2 con PSEX1.
Con hasta cinco exteriores sirve [Cinco exteriores](../RESULTADO.md#1-conjetura-a-literal-hasta-cinco-exteriores).
Si solo dos pesos superan $c$, pueden compartir grupo en una lista como máximo.
Se aplica [Sectores](SECTORES_CON_EXTERIORES_GRANDES.md), SEG1.
Si aparece $c+1$ usamos [Cruce de tres columnas](CRUCE_DE_TRES_COLUMNAS.md), CTRCX2.
En otro caso elegimos un tercer grande $A$ y aplicamos PSEX1 y AETE1.

## 2. Ajustar los cruces

Los §§2 a 4 de SCEX sirven desde $c=6$ par.
En efecto, DMAS1 y DMAS2 no requieren $c\ge10$.
En los cuatro reemplazos se mantienen $a,y\ge c$, $a+y\ge D$ y $D+H-a-y\ge c$.
La fórmula de SCEX, §3, da los mismos valores y edades hasta $2c+2$.
El contacto central del §4 usa $L+c-1\ge2c+1$.
Así conservamos la normalización, los ajustes para regresar y las relaciones
$$
                    M=X+2Y=0,\qquad Y\ge0.
$$

En las coordenadas de [Vecinos](VECINOS_A_DISTANCIA_DOS.md), VADD1, §4,
usemos la tabla siguiente.
Escribimos $Q$ para el histograma central y $V=Q+[P]([d]-[r])$.

| Paso | $r$ | $H$ | $d$ | $h$ | $V_0$ | $V_c-cV_0$ | $V_{c+1}-cV_0$ | $V(-1)$ |
|---|---|---|---|---|---|---|---|---|
| I | 3 | $c+6$ | $c$ | 3 | 2 | 1 | 2 | 2 |
| II | 3 | $c+3$ | $c-1$ | 1 | 2 | 0 | 0 | $-2$ |
| III | $c-1$ | $3c-3$ | $c-3$ | $c-1$ | 3 | $-3$ | $-5$ | $-2$ |

Pongamos $m=\lceil(L-d)/c\rceil$.
Las bases son $(r,0,h-mc)$ y las cimas $(c,H,h+d)$.
Marcamos
$$
 (r,c),\quad(P,H),\quad(P+d+jc,h-jc)\quad(0\le j<m),\quad(P+L,h+d).
$$
Solo en III añadimos $(c,2c-1)$.

En III para $c=6$ resulta $m=2$. En los demás casos $m=1$.
Como $d+(m-1)c<L\le d+mc$, usamos
[Rotar por diagonales](ROTAR_POR_DIAGONALES.md), RPDG3,
con alturas $d$ y $m$ copias de $c$ desde arriba.
La derecha aporta $[L]([d]+m[c])$ y su edad máxima no supera $L+c-2$.
La esquina de base está protegida por $d+mc\ge L$.
La segunda marca diagonal, cuando aparece, queda a altura $-1$.
Su distancia horizontal al borde central es $d+c>c$.
Por tanto conserva las edades del centro, incluidas las filas ordinarias anteriores.

En los tres pasos se tiene $c+r\ge P$, $d+h\ge c$ y $L+d+h\ge H$.
Cuando domina $(P+d,h)$, su suma es $P+d+h\ge P+c$.
Así la base central queda protegida y la esquina derecha no produce atajos.
Las filas izquierdas nuevas usan $(r,c)$ y aportan $z^r[A][c-r]$.
Las posteriores solo pueden cruzar hacia marcas a distancia horizontal al menos $c$.
Los contactos de las filas centrales posteriores siguen ordinarios pues $h<H$.

En I y II las tres primeras abscisas hasta altura $c$ usan $(3,c)$.
Las otras hasta $h$ usan la primera diagonal pues $d+h\le H$.
El resto usa la esquina central. Por tanto
$$
       Q=[3][c]+z^d[P-3][h]+[P-3][H-h]+z^{c-1}[3][H-c].
$$
En II queda
$$
       V=2[P][c-1]-z^c[3][2]+z^{c-1}\bigl([c-1]+[3]^2\bigr).
$$
Así $V(-1)=-2$ y $(1-z)^2V\equiv2-2z^c\pmod{z^{c+2}}$.
En I la primera fórmula da los mismos coeficientes que en SCEX.
En III se mantienen los destinos centrales de VADD1.
En particular la primera diagonal sirve las últimas tres abscisas hasta $c-1$.
Así
$$
 Q=[c-1][c]+z^{c-3}[3][c-1]+[c]+z[c-1]^2
          +z^2[c][c-2]+[2][2c-2].
$$
Estas fórmulas dan la tabla, los empates $V_i=(i+1)V_0$ para $i<c$
y la cota de edad $2c+2$ en el centro.
Para verificar los coeficientes de $[u][v]$ en grado $i$ basta
$\max(0,\min(i+1,u,v,u+v-1-i))$.

El histograma total es
$$
 R_A+mR_L+V+([P]-[A])[r]+([L]-[P])[d].
$$
Se cumplen los empates iniciales, luego hay separación $c$.
El crecimiento derecho es $d+mc$.
El término $mR_L$ se cancela al descontar las referencias.
Así el error sigue siendo el de SCEX, §5.
Por DMAS1 y $M=0$ su valor es $w(V)$.
Los ajustes de regreso dan $2Z\le0$ y $-2Z\le0$ en I y II.
Luego III da $-3X-5Y=Y\le0$ y todos los coeficientes se anulan.
La ampliación final de SCEX usa solo $P+L>2c$ y
$A+P+L\ge\max(A,L)+2c+2$.
Ambas se cumplen y resulta PSEX1. $\square$

## 3. Control auxiliar

El [programa](par_seis_ocho.py) comprueba los tres cruces por distancias a las marcas.
Toma $c=6,8$ y todos los enteros $c+2\le A\le4c+2$.
Reproduzca el [registro](par_seis_ocho.log) con Python 3.12 y aserciones activas.

~~~sh
python3 -B par_seis_ocho.py | diff - par_seis_ocho.log
~~~
