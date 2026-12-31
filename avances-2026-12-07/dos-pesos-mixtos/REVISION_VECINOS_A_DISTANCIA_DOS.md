# Revisión de vecinos a distancia dos

31 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
Prueba candidata a mano. No hay prueba general.
Ningún humano revisó este texto.

Revisé [Vecinos a distancia dos](VECINOS_A_DISTANCIA_DOS.md).
Recibí los parámetros de las construcciones antes de leer la nota.
Comprobé los contactos y los valores sin consultar programas ni registros del autor.

## Primera vuelta

### Fases y reemplazos

Para DMAS1 sirve la terna ordenada $P,\min(A,L),\max(A,L)$.
Si $A>L$, DMAS2 no enuncia directamente el ajuste en orden $A,P,L$.
Señalé que basta repetir los pasos del orden $L,P,L$.
El contacto inicial, los montos y las fases resultantes solo dependen de $P,L$.
Como $\gcd(c,3)$ es impar, alcanza la igualdad de sumas.

La diferencia $[L]-[P]=z^P$ permite aplicar $F_{PL}=0$.
Los pesos de los grados $P,\ldots,P+c-1$ son iguales.
Tras restar área, valen cero.
En esta normalización ambos rectángulos valen $M$.

Para un ancho $W$ con marcas $(a,y),(W,H)$ obtuve
$$
 [a][y]+[W][H-y]+z^{H-y}[W-a][y].
$$
Las primeras $a$ abscisas hasta $y$ usan la primera marca.
Las restantes hasta $y$ producen el último sumando.
El bloque siguiente no mejora la esquina pues $a+y\ge W$.
Los valores del error, en el orden de los tres reemplazos, son
$$
 M/c,\qquad -M/c,\qquad M/c-Y .
$$
Así $M=0$ e $Y\ge0$.
En el reemplazo central la primera esquina superior derecha ordinaria está en altura $c$.
Su suma local $L+c>2c+1$ protege la esquina del centro.
La primera fase libre permite elegir cualquier suma para el paso de incremento uno.

### Cruces

Sean $r$ la base izquierda y $Q$ el histograma central.
Desde la izquierda, las filas nuevas alcanzan $(r,c)$ con destino de suma $r+c$.
La siguiente esquina propia tiene suma $2c>r+c$.
Las celdas anteriores conservan la esquina de base o una anterior.
Las posteriores solo pueden cruzar hacia marcas a distancia horizontal al menos $c$.
La contribución es $z^r[A][c-r]$.
Tras quitar la referencia, queda $-[A]U_r$.
Esto vale lo mismo que $-[P][r]$ por DMAS1 y $M=0$.

A la derecha, RPDG3 usa alturas $d,c$ desde arriba.
En el segundo cruce exige $2c-3\ge c+3$.
Aquí interviene $c\ge6$.
Da $R_L+[L][d]$, con referencia de valor cero.
Por tanto basta evaluar $Q+[L][d]-[P][r]$.

En el cruce positivo, hasta altura dos, la diagonal sirve desde la tercera abscisa.
La suma de sus coordenadas es $P+c+2<P+c+4$.
Las dos primeras abscisas usan $(2,c)$ hasta altura $c$.
El resto va a la esquina central.
Obtuve
$$
 Q=[2][c]+z^c[c][2]+[P][4]+z^4[c][c-2].
$$
En el negativo, la diagonal tiene suma $P+2c-4=3c-2$.
La diagonal gana por uno frente a $(c,2c-1)$.
Sirve hasta altura $c-1$ en las tres últimas abscisas, incluida $c$.
A partir de altura $c$, esta abscisa usa $(c,2c-1)$ hasta su ordenada.
El histograma resulta
$$
 Q=2[c-1][c]+z^{c-1}+z^{c-3}[3][c-1]+z^{c-2}[2][c]+[P][c-2].
$$
Inicialmente omití la abscisa $c$ al descomponer este cruce.
Corregí esa cuenta al comparar las sumas de los destinos.
El cambio añade $z^{c-1}-z^{2c-2}$ a aquella cuenta incompleta.
Los grados $c,c+1$ no detectan ese error.
Por eso contrasté también los histogramas completos.

Para $Q+[L][d]-[P][r]$ los empates iniciales tienen multiplicidades dos y tres.
Las diferencias respecto de $c$ veces estas multiplicidades son $(1,2)$ y $(-3,-5)$.
Los incrementos de suma son dos y menos cinco módulo $c$.
Se completan con $c-2$ y cinco incrementos unitarios.
Los signos dan $X+2Y\le0$ y $-3X-5Y\le0$.
Sumando la segunda desigualdad al triple de la primera se obtiene $Y\le0$.
En consecuencia $X=Y=0$.

## Segunda vuelta

La nota incluye el traslado de caminos desde $L,P,L$.
Revisé los contactos de los cruces y los cortes centrales de sus dos fórmulas.
En particular la diagonal negativa toma efectivamente tres abscisas.
Las dos descomposiciones coinciden con las anteriores por partición de rectángulos.
El cambio de $[L][d]$ a $[P][d]$ conserva los coeficientes hasta $c+1$.
Su diferencia tiene valor nulo tras la normalización.

Para $A$ arbitrario se puede volver a normalizar por la suma de los tres rectángulos.
La desigualdad de inserción multiplicada por $A$ pasa a
$-S(P+L-J)\mu\le0$.
El factor $P+L-J$ es positivo pues $J<2c$.
El relleno completo da el signo opuesto.
Para la ampliación de AETE se cumple $S\ge\max(A,L)+2c+2$.

En VADD2, [Catorce caídas](CATORCE_CAIDAS.md), §3, cubre $c\le5$.
Una sola pareja grande puede estar junta en una lista a lo sumo.
Esto permite [SEG1](SECTORES_CON_EXTERIORES_GRANDES.md) cuando solo hay dos grandes.
Si existe un tercer grande, basta distinguir si alguno pesa $c+1$.
No encontré objeciones pendientes a VADD1 ni a VADD2.

## Control auxiliar independiente

El [programa](revision_vecinos_a_distancia_dos/revision.py) recorre $6\le c\le20$.
Calcula las edades desde arriba y desde la derecha.
Cada celda sin marca toma el mínimo de sus vecinas más uno.
Controla también las filas ordinarias contiguas, la edad máxima y los empates iniciales.

- Ensaya 780 reemplazos, incluidos los centrales, recorriendo todas las fases de la columna libre.
- Comprueba 150 cruces para $A=P,L,L+1,2c+2,4c+1$.
  Contrasta los tres histogramas y calcula los signos.
- Comprueba la identidad de ampliación para $P\le A\le4c+2$, en 600 casos.

Los ensayos finitos no intervienen en la prueba a mano.
Reproduzca el [registro](revision_vecinos_a_distancia_dos/revision.log) con Python 3.12 y aserciones activas.

~~~sh
cd revision_vecinos_a_distancia_dos
python3 -B revision.py | diff - revision.log
~~~
