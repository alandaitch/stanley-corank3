# Salto de dos entre exteriores con peso central impar

31 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
Prueba candidata de SIEX1, a mano para $c\ge13$.
Para $c=7,9,11$ se usan también tres controles finitos.
SIEX2 usa además resultados asistidos por cómputo.
No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Fijemos $c\ge7$ impar, $P=c+2$, $L=c+4$ y $A\ge P$.
Pongamos $T=\max(A,L)$ y $B=c+T-2$.

**Teorema candidato SIEX1.** La terna $A,P,L$ satisface la hipótesis del cono
de [Ampliar las edades](AMPLIAR_EDADES_EN_TIRAS.md), AETE1,
con separación $c$ y edad máxima $B$.

**Corolario candidato SIEX2.** Consideremos una recta en una simplificación ponderada
de rango tres sin lazos. Sean $c\ge3$ impar y dos pesos exteriores $c+2,c+4$.
Bastan suficientes centros de peso $c$ para realizar el vector $h$ de independencia
del dual como una O-sucesión pura.
El umbral depende solo de $c$ y de la masa exterior.
Los demás pesos quedan libres.

Para $c\le5$ sirve [Catorce caídas](CATORCE_CAIDAS.md), §3.
Con hasta cinco exteriores usamos [Cinco exteriores](../RESULTADO.md#1-conjetura-a-literal-hasta-cinco-exteriores).
Si solo dos pesos superan $c$, pueden compartir grupo en una lista como máximo.
Sirve [Sectores](SECTORES_CON_EXTERIORES_GRANDES.md), SEG1.
Si aparece $c+1$ aplicamos [Cruce de tres columnas](CRUCE_DE_TRES_COLUMNAS.md), CTRCX2.
En los casos restantes elegimos un tercer grande $A$ y aplicamos SIEX1 y AETE1.

## 2. La suma alternada

Sea $w$ un funcional no positivo sobre los cambios de histograma.
Usamos las convenciones de [Dos mínimos](DOS_MINIMOS.md), DMPX, §2.
Escribimos $[j]=1+z+\cdots+z^{j-1}$, $[0]=0$ y $R_j=[j][c]$.
La referencia para un crecimiento $h$ en ancho $D$ es $(h/c)R_D$.
Se descuenta al valorar los cambios, incluso tras modificar $w$ por área.
Un ciclo que recupera las fases tiene error de valor no positivo.
Se permite cualquier orden y cualquier suma inicial.

Por [Dos unidades más](DOS_MAS.md), DMAS1, todos los intercambios permitidos valen cero.
Se ordenan $A,L$ al aplicar ese lema.
En $A,P,L$ se alcanzan todas las ternas de igual suma.
En efecto, $\gcd(c,L)$ es impar.
Los caminos de DMAS2 en $L,P,L$ sirven sin cambiar los montos ni los contactos.
Estos solo dependen de los dos últimos anchos.

Para cualquier polinomio $J$ de grado menor que $c$, DMAS1 da
$$
 w\bigl(([A]-[P])J\bigr)=\frac{J(1)}{c}w(R_A-R_P).                 \tag{1}
$$
Basta tomar $J=[r]$ para $1\le r\le c$, que forman una base.
También vale con $L$ en lugar de $A$.
Como $[L]-[P]=z^P[2]$, son constantes las sumas de dos pesos consecutivos
entre los grados $P$ y $2c+2$.
Tras quitar área, esos pesos son $Z(-1)^i$ en grado $i$.

Para histogramas $Q$ con separación $c$ definamos
$$
 x(Q)=Q_c-cQ_0,\qquad y(Q)=Q_{c+1}-cQ_0,\qquad e(Q)=Q(-1)-Q_0.
$$
En grado a lo sumo $2c+2$ quedan cuatro coeficientes libres.
$$
                  w(Q)=M Q_0+Xx(Q)+Yy(Q)+Ze(Q).
$$
En particular $w(R_P)=w(R_L)=M$ pues $c,P,L$ son impares.
Todavía se desconoce $w(R_A)$.

En ancho terminal $D$ usemos las marcas $(a,h),(D,K)$ desde base cero.
Las otras columnas quedan ordinarias.
El histograma del paso es
$$
 Q=[a][h]+[D][K-h]+z^{K-h}[D-a][h].
$$
Las primeras $a$ abscisas hasta altura $h$ usan la primera marca.
Los demás destinos son la esquina.
Se cumplen $a,h\ge c$, $D+K-a-h\ge c$ y $a+h\ge D$.
Estas desigualdades protegen la separación, la base y las columnas precedentes.
La edad máxima no supera $2c+2$ por la fórmula.
Repetimos cada paso $c$ veces entre tramos ordinarios para cerrar las fases.

| $D$ | $a$ | $h$ | $K$ | $x(Q)$ | $y(Q)$ | $e(Q)$ |
|---|---|---|---|---|---|---|
| $L$ | $c+2$ | $c$ | $2c-2$ | 0 | 0 | 0 |
| $P$ | $c$ | $c+3$ | $2c+1$ | 0 | 0 | $-1$ |
| $P$ | $c+1$ | $c$ | $2c-1$ | 0 | $-1$ | $-1$ |
| $P$ | $c$ | $c$ | $2c-2$ | $-1$ | $-2$ | 0 |

Las primeras dos filas, descontando $(K/c)M$, dan
$$
                       M\le0,\qquad Z\ge-M/c.                       \tag{2}
$$
La última da $2M/c-X-2Y\le0$.
El cuadrado terminal de lado $P$ con una marca da la desigualdad opuesta.
Su edad máxima es $2P-2=2c+2$ y sus valores son $x=1,y=2,e=0$.
Luego
$$
                              X+2Y=2M/c.                             \tag{3}
$$

## 3. Un cilindro de ocho marcas para $c\ge13$

Buscamos $e(Q)>0$ sin presuponer el signo de $w(R_A)$.
Usaremos cilindros de ancho $W=A+P+L$ y período vertical $H$.
Las abscisas se cuentan desde uno.
Las ordenadas se leen hacia arriba módulo $H$.

Sea $a$ el menor impar con $a\ge7$ y $4a\ge c+3$.
En particular $c\ge2a-1$.
Definamos
$$
\begin{gathered}
 b=a-4,\quad m=c-2a+4,\quad n=2a-2,\quad d=c-a,\\
 t=a+m=c-b,\quad g=t+n=c+a+2,\quad s=d+2,\\
 u=c+b,\quad v=2c-a,\quad H=u+v=3c-4.
\end{gathered}
$$
En particular $m\ge3$ y $m+n=c+2$.

| Marca | Abscisa | Ordenada |
|---|---|---|
| 0 | $W$ | 0 |
| 1 | $W$ | $u$ |
| 2 | $W-a$ | $u+c$ |
| 3 | $W-t$ | $c$ |
| 4 | $A+t$ | $H-a+2$ |
| 5 | $A+a$ | $2d+2$ |
| 6 | $A$ | $3c-2a+2$ |
| 7 | $A$ | $s$ |

### Perfiles verticales

Sea $J$ el histograma de edades en una abscisa con marcas.
Cada franja termina en una abscisa marcada.
Comienza inmediatamente después de la abscisa marcada anterior, leyendo de izquierda a derecha.
Una franja así de ancho $r$ aporta $[r]J$.
La última franja izquierda incluye todas las abscisas desde uno hasta $A$.

La tabla recorre las franjas de derecha a izquierda.
En cada fila los destinos están en orden cíclico de ordenada.
Cada destino aporta $z^i[j]$ al perfil.
Aquí $i$ es la distancia horizontal hasta él.
El número $j$ cuenta las filas desde el destino anterior, excluido, hasta él, incluido.
En la cuarta fila se incluye el destino 1 solo si $c\ge3a$.

| Ancho | Destinos | Perfil |
|---|---|---|
| $a$ | $0,1$ | $[v]+[u]$ |
| $m$ | $0,1,2$ | $z^a([d]+[u])+[c]$ |
| $n$ | $0,3,1,2$ | $z^t[d]+[c]+z^t[b]+z^m[c]$ |
| $m$ | $0,3,(1),4$ | $z^g[a-2]+z^n[c]+D$ |
| $a$ | $5,4$ | $[v]+z^m[u]$ |
| $A$ | $7,5,6,4$ | $[c]+z^a[d]+[c]+z^t[b]$ |

En la cuarta fila
$$
 D=\begin{cases}
       z^g[b]+[2d+2],&c\ge3a,\\
       [2c-a-2],&c<3a .
    \end{cases}
$$

Para comprobar los destinos, en cada abscisa basta mirar las alturas de las marcas.
Si falta una marca alcanzable en esa fila, sumamos uno al valor de arriba.
Desde cada altura marcada se compara la distancia horizontal con el próximo destino.
Entre destinos conservados de ordenadas sucesivas $y,y'$ y distancias horizontales $i,i'$
basta comprobar $i\le y'-y+i'$ levantando $y'$ al período siguiente si hace falta.
Esto hace que sus sumas de coordenadas no disminuyan.
Al pasar a la izquierda se suma la misma distancia a todos los destinos anteriores.
Un destino descartado sigue siendo innecesario.

En la segunda fila se inserta 2 después de 1, pues $a\le c$.
En la tercera se inserta 3 después de 0, pues $t\le c$.
En la cuarta, la ordenada de 4 supera la de 2 en $m-2$.
El destino 2 está a distancia horizontal $n+m$, luego se descarta.
Desde la altura de 1 cuesta $2d+2$ llegar a 4.
El destino 1 cuesta $g$ y se conserva cuando $g\le2d+2$.
El destino 3 se conserva pues $n\le2c-a-2$ y $n\le b+g$.
El 0 se conserva por $g\le c+n$.

En la quinta fila se conserva 4 pues $m\le v$.
Desde las alturas de 0 y 3, el destino 5 cuesta $2d+2$ y $m-2$.
Son menores que $g+m$ y $n+m$ respectivamente.
Si se conservó 1, su altura $u$ es menor que $2d+2$.
También allí se prefiere 5, pues $2d+2-u<g+m$.
En la última fila, las diferencias de alturas entre destinos son $c,d,c,b$
en el orden de los sumandos.
Los destinos 5 y 4 se conservan por $a,t\le c$.

### Cuenta de coeficientes

Por la tabla, el último perfil $J$ tiene grado $c-1$ y $J(1)=H$.
Su franja aporta $[A]J$ y la edad máxima es $A+c-2$.
En el resto las edades no superan $2c+2$.
Para comprobarlo, cada producto $z^i[r][j]$ exige $i+r+j\le2c+4$.
En la cuarta fila se usa $m+2d+2=3c-4a+6\le2c+3$
si $c\ge3a$, o $m+2c-a-2=3c-3a+2<2c+2$ en otro caso.
Los demás términos se acotan usando $m+n=c+2$ y $g=t+n$.

Sea $Q$ el histograma obtenido al poner $P$ en lugar de $A$.
Multipliquemos las seis contribuciones por $(1-z)^2$ y reduzcamos módulo $z^{c+2}$.
En el orden de la tabla quedan
$$
\begin{array}{l}
 2-2z^a,\\
 1+2z^a-2z^c-z^m-2z^t,\\
 1+z^m+2z^t-2z^c-z^n,\\
 1+z^n-z^m,\\
 1+z^m-z^a-z^t,\\
 2+z^a+z^t-4z^c.
\end{array}
$$
La suma es $8-8z^c$.
Tenemos $Q_0=8$, los empates iniciales y $x(Q)=y(Q)=0$.
Al evaluar en $-1$ las seis contribuciones dan $1,1,0,3,1,3$.
Por tanto $e(Q)=1$.

El histograma verdadero $Q+([A]-[P])J$ conserva los empates iniciales.
Esto da separación en el cilindro como en [Cono de tres anchos](CONO_DE_TRES_ANCHOS.md), CRTX, §2.
Por (1), tras descontar $(H/c)(R_A+R_P+R_L)$, el valor del error es
$$
 w(Q)-\frac{3H}{c}M=(-1+12/c)M+Z.                                 \tag{4}
$$

## 4. Cortes del cilindro

Conservemos las marcas desde la fila cero hasta la fila $s$ de un período posterior.
En el corte superior volvemos a medir desde cero en ese último período.
Por debajo y por encima continuamos con columnas ordinarias de anchos $A,P,L$.
Sus abscisas derechas son $A,A+P,W$.

Por debajo, las últimas esquinas ordinarias quedan a alturas $2-a,0,-c$ respectivamente.
La primera está $c$ filas por debajo de 7.
De las marcas conservadas anteriores a 7, solo está 0, a más de $c$ abscisas.
Hasta altura $c-1$, las únicas marcas del cilindro son 0 y 7.
Ambas distan horizontalmente al menos $c$ del borde $A+P$.
La esquina derecha está $c$ filas por debajo de 0.
Por tanto los triángulos quedan separados.
El primer hueco inferior llega a 7 con edad a lo sumo $A+c-2$.
En efecto la primera fila del hueco es $3-a$ y $s-(3-a)=c-1$.
El hueco derecho llega a 0 con edad a lo sumo $L+c-2$.
El centro no tiene hueco.

Por encima, las primeras esquinas ordinarias quedan a alturas $s+c,s+1,c$ respectivamente.
Estas alturas se miden desde cero en el último período.
Respecto de la fila $s$ son $c,1,c-s$.
Hasta el corte quedan 7 a altura $s$ y 0 a altura cero.
Todas las marcas anteriores están a altura a lo sumo $2-a$.
De ellas a las nuevas esquinas hay al menos $c$ filas.
Las posibles proximidades de 7 y 0 se excluyen como en el corte inferior.

Para las edades, en las filas hasta $2-a$ sirven aún 4 y 0,
tomando 4 en el período anterior, a altura $2-a$.
En efecto, para $x\le A+t$ la marca 4 tiene suma de coordenadas
$A+t+2-a=A+c-2a+6$.
Todas las marcas suprimidas por el corte superior tienen suma mayor o igual.
Para $x>A+t$ la marca 0 tiene suma $W$.
La primera marca suprimida de esa zona es 3, con suma $W+b$.
Ninguna posterior mejora el destino.
Por tanto no aumentan las edades hasta la fila $2-a$.

Entre $3-a$ y $s$ se llega a 7 desde la izquierda.
En el centro se llega a la nueva esquina de altura $s+1$.
La edad es a lo sumo $P-1+s+1-(3-a)=2c+1$.
En la derecha se usa 0 hasta la fila cero y luego la esquina de altura $c$.
Por encima de $s$ bastan las esquinas ordinarias.
Todas las edades respetan la cota $B$.

Prolonguemos los márgenes ordinarios y completemos por columna hasta bordes horizontales comunes.
Sirve el relleno de [Tiras hasta ocho caídas](TIRAS_HASTA_OCHO_CAIDAS.md), §2,
como en CRTX, §2.
Cada extremo altera una cantidad acotada de celdas.
La inserción de AETE, §2, permite dividir por el número de períodos.
Así (4) es no positivo.
Como $c>12$, (2) implica $M=Z=0$.

## 5. Tres cilindros pequeños

Esta sección es asistida por cómputo.
Para $c=7,9$ usamos solo el sufijo $P,L$.
La primera columna queda ordinaria, pues para cruzar hacen falta al menos $c$ pasos.
Para $c=11$ usamos los tres anchos y damos los datos con $A=P$.

| $c$ | $H$ | Marcas de un período |
|---|---|---|
| 7 | 15 | $(20,0),(17,7),(14,14),(10,11),(7,3)$ |
| 9 | 21 | $(24,0),(23,9),(18,18),(10,17),(9,5)$ |
| 11 | 28 | $(41,0),(41,13),(30,14),(29,25),(18,7),(13,1),(13,18)$ |

Los cortes se hacen como en el §4.
Se retienen las marcas desde la fase inferior hasta la superior, ambas inclusive,
separadas por tantos períodos como se quiera.
Las alturas de las esquinas se expresan respecto de cada fase de corte.

| $c$ | Fase inferior | Últimas esquinas | Fase superior | Primeras esquinas |
|---|---|---|---|---|
| 7 | 0 | $(-4,-7)$ | 0 | $(6,7)$ |
| 9 | 0 | $(-4,-9)$ | 0 | $(6,9)$ |
| 11 | 13 | $(-6,-6,-11)$ | 7 | $(11,3,4)$ |

El [control](salto_impar.py) comprueba las distancias periódicas, los empates y ambos cortes.
Una marca $(u,v)$ con $u\ge x$ ofrece a $(x,y)$ distancia
$u-x+((v-y)\bmod H)$ en el cilindro.

En cada corte pongamos la fila de corte a altura cero.
Para dos marcas $(u,v),(X,t)$ con $v\ge t$ basta verificar
$
             \max(|u-X|,v-t+\max(0,u-X))\ge c .
$
En efecto, su predecesora común más próxima es $(\min(u,X),t)$.
Así se verifica la disjunción de los triángulos en cada contacto.
Solo hace falta comparar las esquinas inmediatas con el período contiguo.
Las demás marcas distan al menos $c$ filas del contacto opuesto pues $H\ge c$.

Para las edades ponemos $B_0=2c+2$ y separamos los dos cortes más de $2B_0$ filas.

- Abajo, sea $Y$ la menor altura de las últimas esquinas ordinarias.
  Controlamos las filas $Y+1,\ldots,-1$ con esas esquinas y el primer período retenido.
  Para filas anteriores bastan las pilas ordinarias.
  Desde cero se mantienen disponibles los destinos del cilindro hasta cerca del corte superior.
- Arriba controlamos las filas $-B_0,\ldots,0$.
  Usamos las primeras esquinas ordinarias y todas las marcas retenidas en esas filas.
  Por debajo sigue disponible todo destino periódico de edad a lo sumo $B_0$.
  Por encima bastan las pilas ordinarias.
- En cada fila alcanza verificar la primera abscisa y las siguientes a marcas.
  Entre tales posiciones las distancias decrecen al avanzar hacia la derecha.

La columna izquierda del caso once se prolonga desde $P$ hasta $A$
trasladando todas las marcas $A-P$ abscisas a la derecha.
En efecto ninguna está a la izquierda de la abscisa $P$.
En el cilindro, el perfil allí tiene grado menor que $c$.
El cambio es $([A]-[P])J$ como en el §3.
En los cortes, cada nueva abscisa hacia la izquierda aumenta la edad en uno.
El control verifica la cota $2c$ en la primera abscisa con $A=P$.
Así se respeta $B$ para todo $A$.
Los triángulos siguen separados.

Para cada histograma $Q$ de los anchos tabulados se obtiene

| $c$ | $Q_0$ | $x(Q)$ | $y(Q)$ | $e(Q)$ |
|---|---|---|---|---|
| 7 | 5 | $-3$ | $-6$ | 1 |
| 9 | 5 | $-2$ | $-4$ | 1 |
| 11 | 7 | 1 | 2 | 1 |

Sea $j=2$ en los dos primeros casos y $j=3$ en el último.
Por (1) y la referencia se resta $(jH/c)M$ a $w(Q)$.
Usando (3), el error vale
$$
                 \bigl(Q_0+(2x(Q)-jH)/c\bigr)M+Z .
$$
El coeficiente de $M$ es $-1/7,-1/9,-5/11$, respectivamente.
La inserción y (2) dan $M=Z=0$ en los tres casos.

## 6. Terminar la anulación

Por (3) tenemos $X+2Y=0$.
La tercera fila del §2 da $Y\ge0$.
Usemos la segunda fila en la columna central de $A,P,L$.
La primera columna queda ordinaria y su fase es libre.
La última sigue ordinaria con primera altura positiva $c$ sobre la base central.
Como $L+c\ge2c+1$, no acorta el paso.
El crecimiento central es $2c+1$.
El error vale $-M/c-Z=0$, descontada la referencia.
Desde cualquier suma inicial podemos alcanzar estas fases por DMAS2.
El paso aumenta la suma en uno.
Así podemos cerrar sin coste cualquier paso en este orden.

Repetimos el segundo cruce de [Vecinos a distancia dos](VECINOS_A_DISTANCIA_DOS.md), VADD1, §4.
En sus coordenadas usemos
$$
      r=c-1,\quad H'=3c-3,\quad d'=c-3,\quad h=c-1.
$$
La esquina derecha se aleja una unidad al aumentar $L$.
Sigue sin acortar los destinos centrales.
La base derecha está protegida porque $d'+c=2c-3\ge L$ para $c\ge7$.
La rotación aporta $[L]([c]+[d'])$ y respeta la edad máxima $L+c-2$.
La columna izquierda y el histograma central $Q'$ no cambian.
Se conserva la separación por la misma cuenta de empates.
Descontando referencias y aplicando (1), queda el valor de
$$
 Q'+[P]([d']-[r])-\frac{H'+d'-r}{c}R_P .
$$
La suma de fases cambia en menos cinco módulo $c$.
Completamos con cinco aumentos unitarios y ajustes de suma fija.
Por la tabla de VADD1 resulta $-3X-5Y=Y\le0$.
Luego $X=Y=0$.

Así $w$ se anula en $E_{c,2c+2}$ de AETE en la normalización usada.
Para ampliar, normalicemos ahora por $w(R_A+R_P+R_L)=0$.
El valor en ese espacio es una constante $\mu$ por celda.
Como en VADD1, §5, el relleno da $\mu\le0$ y $w(R_A)=-c(P+L)\mu$.
Elijamos $c\le J'<2c$ con $c\mid W-J'$.
En ancho $J'$ usemos el relleno.
A su derecha pongamos rectángulos de ancho $c$ y altura $A$.
La inserción da
$$
        (W-J')\frac{w(R_A)}{cA}+J'\mu\le0 .
$$
Por tanto $W(P+L-J')\mu\ge0$ y $\mu=0$.
Los tres rectángulos valen cero.
AETE, §3, completa las edades altas porque $W\ge T+2c+2$.
La separación de conos de CRTX, §2, prueba SIEX1. $\square$

## 7. Reproducción

El [programa](salto_impar.py) realiza el control finito del §5.
Para la familia del §3 las comprobaciones son auxiliares.
Se toman los impares $13\le c\le63$ y $A=c+2,c+3,c+4,3c+1$.
Reproduzca el [registro](salto_impar.log) con Python 3.12 y aserciones activas.

~~~sh
python3 -B salto_impar.py | diff - salto_impar.log
~~~
