# Los vecinos a dos y tres unidades del peso de los centros

31 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
Prueba candidata a mano de VADD1.
El corolario usa también resultados asistidos por cómputo.
No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado

Fijemos $c\ge6$, $P=c+2$, $L=c+3$ y $A\ge P$.
Sea $T=\max(A,L)$.

**Teorema candidato VADD1.** La terna $A,P,L$ satisface la hipótesis del cono
de [Ampliar las edades](AMPLIAR_EDADES_EN_TIRAS.md), AETE1,
con separación $c$ y edad máxima $c+T-2$.

**Corolario candidato VADD2.** Consideremos una recta en una simplificación ponderada de rango tres sin lazos.
Sean $c\ge2$ y dos pesos exteriores $c+2,c+3$.
Bastan suficientes centros de peso $c$ para realizar el vector $h$ de independencia
del dual como una O-sucesión pura.
El umbral depende solo de $c$ y de la masa exterior.
Los demás pesos son arbitrarios.

Para hasta cinco exteriores sirve [Cinco exteriores](../RESULTADO.md#1-conjetura-a-literal-hasta-cinco-exteriores).
Supongamos en adelante al menos seis exteriores.
Para $c\le5$ véase [Catorce caídas](CATORCE_CAIDAS.md), §3.
Si solo dos pesos superan $c$, su pareja aparece junta en una sola lista como máximo.
Así sirve [Sectores](SECTORES_CON_EXTERIORES_GRANDES.md), SEG1.
Si aparece $c+1$, sirve [Cruce de tres columnas](CRUCE_DE_TRES_COLUMNAS.md), CTRCX2.
En los demás casos elijamos cualquier tercer peso $A>c$.
Apliquemos VADD1 y AETE1.

## 2. Tres coeficientes

Tomemos un funcional $w$ no positivo en los cambios.
Usemos las convenciones de [Dos mínimos](DOS_MINIMOS.md), DMPX, §2.
Se permite cualquier orden y cualquier suma inicial de fases en los ciclos.
Abreviemos $[i]=1+z+\cdots+z^{i-1}$ y $R_i=[i][c]$.

Por [Dos unidades más](DOS_MAS.md), DMAS1, todos los intercambios permitidos valen cero.
Apliquemos ese resultado con los otros dos anchos ordenados.
En el orden $A,P,L$ alcanzamos todas las ternas de igual suma.
En efecto, usemos los caminos de DMAS2 para $L,P,L$.
Como $\gcd(c,L)$ es impar, allí basta la suma.
El primer ancho no interviene en los montos ni en el contacto.
Por tanto sirven los mismos caminos desde cualquier estado en $A,P,L$.

Como $[L]-[P]=z^P$, restar dos montos consecutivos en $F_{PL}=0$
iguala los coeficientes de $w$ en grados $P$ a $P+c-1$.
Aquí el monto $c$ representa cero.
Restemos un múltiplo del área para anular estos coeficientes.
Sobre los histogramas $Q$ con separación $c$ y edad a lo sumo $2c+1$ queda
$$
 w(Q)=M Q_0+ X(Q_c-cQ_0)+Y(Q_{c+1}-cQ_0).
$$
Así $w(R_P)=w(R_L)=M$.
No se presupone nada sobre $w(R_A)$.
Todas las comparaciones descuentan las referencias por crecimiento de DMPX.

## 3. Tres reemplazos terminales

En la última columna de ancho $D$ usemos las marcas $(a,y),(D,H)$.
La base es cero y la cima $H$.
Las columnas anteriores siguen ordinarias por distancia horizontal al menos $c$.
La siguiente esquina ordinaria del mismo ancho no acorta las edades.
Inversamente $a+y\ge D$ protege la base.
Las dos marcas distan $D+H-a-y\ge c$ y sus triángulos son internos.
La edad máxima es el mayor de $a+y-2,D+H-y-2,D+H-a-2$.
En todos los casos es a lo sumo $2c+1$.
El histograma es
$$
 Q=[D][H]+(1-z^{D+H-a-y})[a][y].
$$

| $D$ | $a$ | $y$ | $H$ | $Q_c-2c$ | $Q_{c+1}-2c$ |
|---|---|---|---|---|---|
| $L$ | $c+2$ | $c$ | $2c-1$ | 0 | 0 |
| $P$ | $c$ | $c+3$ | $2c+1$ | 0 | 0 |
| $P$ | $c+1$ | $c$ | $2c-1$ | 0 | $-1$ |

Cada paso puede repetirse $c$ veces entre tramos ordinarios para cerrar las fases.
Restando $(H/c)M$, las dos primeras filas dan $M/c\le0$ y $-M/c\le0$.
Así $M=0$ y la última da $Y\ge0$.

La segunda fila sirve también en la columna central de $A,P,L$.
La tercera queda ordinaria con primera altura positiva $c$.
En efecto $L+c\ge H$ protege la esquina central.
La primera fase es libre.
El paso aumenta la suma en uno sin coste desde cualquier suma, usando los ajustes.
Así cualquier paso admisible en este orden, desde sus propias fases, tiene valor no positivo.
Basta completar hasta la suma inicial y restaurar las fases por DMAS2.

## 4. Dos cruces

Las abscisas son $1-A,\ldots,0$ en la primera columna, $1,\ldots,P$ en la segunda
y $P+1,\ldots,P+L$ en la tercera.
Usamos bases $(r,0,h-c)$ y cimas $(c,H,h+d)$.
En ambos pasos ponemos $(r,c),(P,H),(P+d,h),(P+L,h+d)$.
Solo en el segundo agregamos $(c,2c-1)$.

| Paso | $r$ | $H$ | $d$ | $h$ |
|---|---|---|---|---|
| I | 2 | $c+4$ | $c$ | 2 |
| II | $c-1$ | $3c-3$ | $c-3$ | $c-1$ |

La primera columna usa $(r,c)$ y aporta $z^r[A][c-r]$.
La tercera aporta $[L]([c]+[d])$.
En efecto $d<L\le d+c$ por $c\ge6$.
Su histograma resulta de $[L][c+d]+(1-z^L)[d][c]$.

Las esquinas de base están protegidas por $r+c\ge P$ y $d+c\ge L$.
Desde la izquierda, tras la fila $c$, las marcas externas distan horizontalmente al menos $c$.
Desde el centro la marca de abscisa $P+d$ está debajo de la cima.
La esquina derecha tiene suma al menos $P+H$ en ambos pasos.
Las esquinas ordinarias posteriores tampoco mejoran los destinos.
La edad máxima izquierda es $A+c-2$. En la derecha es a lo sumo $L+c-2$.

### Cuenta de la columna central

En I usamos $(2,c)$ en su rectángulo inferior.
Las dos primeras filas de abscisa mayor que dos usan $(P+c,2)$.
La suma de este destino es $2c+4$, menor que $P+H=2c+6$.
El resto usa la propia esquina. El histograma es
$$
       I_P=[2][c]+z^c[c][2]+[c][c+2]+z^c[2][4].
$$

En II los destinos centrales y el destino diagonal, ordenados por suma creciente, son
$$
          (c-1,c),\quad (2c-1,c-1),\quad(c,2c-1),\quad(P,3c-3).
$$
Usemos el primero alcanzable.
El segundo toma las tres últimas abscisas hasta altura $c-1$.
El tercero toma la abscisa $c$ desde la altura $c$ hasta $2c-1$
y las $c-1$ primeras abscisas desde $c+1$ hasta $2c-1$.
Así obtenemos
$$
 II_P=[c-1][c]+z^{c-3}[3][c-1]+[c]+z[c-1]^2
          +z^2[c][c-2]+[2][2c-2].
$$
Ambas fórmulas dan edad máxima a lo sumo $2c+1$.

Sea $Q$ el histograma central respectivo. Pongamos $V=Q+[P]([d]-[r])$.
Por multiplicación se obtiene la tabla siguiente.
Para comprobarla, el coeficiente de grado $i$ de $[x][y]$ es
$\max(0,\min(i+1,x,y,x+y-1-i))$.

| Paso | $V_i$ para $0\le i<c$ | $V_c$ | $V_{c+1}$ |
|---|---|---|---|
| I | $2(i+1)$ | $2c+1$ | $2c+2$ |
| II | $3(i+1)$ | $3c-3$ | $3c-5$ |

El histograma total es
$$
 R_A+R_L+V+([P]-[A])[r]+([L]-[P])[d].
$$
Las dos diferencias empiezan en grado al menos $c$.
Por la tabla se cumplen los empates iniciales y hay separación $c$.
Para descontar las referencias escribamos $U_i=[i]-(i/c)[c]$, incluido $U_c=0$.
El error es
$$
 V+([P]-[A])U_r+([L]-[P])U_d-\frac{H+d-r}{c} R_P.
$$
Su valor es $w(V)$ por DMAS1 y $M=0$.
El cambio de suma es $H+d-r$, congruente con dos o menos cinco respectivamente.
Por el §3 completamos con $c-2$ o cinco aumentos de una unidad.
Resulta
$$
                 X+2Y\le0,\qquad -3X-5Y\le0 .
$$
Sumando tres veces la primera y una vez la segunda tenemos $Y\le0$.
Como $Y\ge0$, las dos dan $X=Y=0$.

## 5. Ampliación

Al normalizar ahora por $w(R_A+R_P+R_L)=0$, el valor por celda
en $E_{c,2c+1}$ de AETE es una constante $\mu$.
En particular $w(R_A)=-c(P+L)\mu$.
Pongamos $S=A+P+L$ y elijamos $c\le J<2c$ con $c\mid S-J$.
El relleno de AETE, §2, da $\mu\le0$.
En ancho $J$ usemos el mismo relleno.
A su derecha pongamos rectángulos de ancho $c$ y altura $A$.
La inserción periódica da
$$
              (S-J)\frac{w(R_A)}{cA}+J\mu\le0 .
$$
Por tanto $S(P+L-J)\mu\ge0$ y tenemos $\mu=0$.
Así los tres rectángulos tienen valor cero y se anulan las edades iniciales.
AETE, §3, completa las edades altas pues $S\ge T+2c+2$.
Por separación como en [Cono de tres anchos](CONO_DE_TRES_ANCHOS.md), §2, se obtiene VADD1. $\square$

## 6. Control auxiliar

El [programa](vecinos_dos.py) calcula edades mediante distancias a las marcas.
El [registro](vecinos_dos.log) se reproduce con Python 3.12 y aserciones activas.

~~~sh
python3 -B vecinos_dos.py | diff - vecinos_dos.log
~~~
