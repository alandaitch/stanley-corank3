# Períodos con triples

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Interioridad en la cara de los dos primeros empates

Usamos el plano entero con pasos a la derecha y hacia arriba.
Elija un conjunto no vacío de marcas periódico en los dos ejes.
La edad de una celda es la mínima cantidad de pasos hasta una marca.
Un histograma $q$ cuenta las edades en un dominio fundamental de
una retícula de períodos. Pasar a una celda rectangular de períodos
comunes solo multiplica cada histograma por un entero positivo.
Usamos $[u]=1+t+\cdots+t^{u-1}$ e identificamos los coeficientes
de un polinomio con las coordenadas de un vector.

**Teorema candidato a mano.** Sea $b\ge3$ entero. Existe una lista
finita de patrones periódicos de edad a lo sumo $b+1$ cuyos
histogramas están en
$$
 E=\{q\in\mathbb R^{b+2}:q_1=2q_0,\ q_2=3q_0\},
$$
tal que el cono de esos histogramas contiene a $R=[3][b]$ en su interior
relativo a $E$. Equivalentemente, al normalizar por área hay
interioridad en la sección de área uno.

La afirmación es sobre vectores reales en el plano periódico.
Quedan por tratar los bordes de un tablero finito y las correcciones
enteras. Seguimos la estrategia de
[Períodos con dobles](PERIODOS_CON_DOBLES.md), con dos ingredientes
adicionales. Una familia de retículas permite comparar sumas
parciales vecinas. Un patrón de siete marcas resuelve una igualdad
que esas comparaciones dejan pendiente.

## 2. Una retícula para cada diagrama en L

Sean $p,q,r,s,t$ enteros positivos con
$$
 p+q+r=s+t,\qquad \min(s,t)>\max(p,q,r).
$$
Aquí la letra $t$ solo en este apartado designa un número, y se
usa $z$ para la variable. Existe un patrón con histograma
$$
 \frac{1-z^p-z^q-z^r+z^s+z^t}{(1-z)^2}.                         \tag{1}
$$

En efecto, ponga $u=t-r,\ v=s-p$. Se tiene $u+v=q$,
$0<u<p,\ 0<v<r$. Marque la retícula generada por
$(p,v-r)$ y $(u-p,r)$. Sus clases tienen representantes en
$$
 \{(x,y):0\le x<p,\ 0\le y<r,\ x<u\text{ o }y<v\}.
$$
Para verlo, todo vector no negativo con $x\ge p$ se puede reducir
restando el primer generador. Las coordenadas siguen no negativas
y su suma baja en $s-r>0$. Si $y\ge r$ use el segundo generador,
con descenso $t-p>0$. Si $x\ge u$ e $y\ge v$ reste la suma de
ambos. Cada clase tiene vectores no negativos porque la retícula
tiene índice finito. El número de representantes obtenidos es
$pr-(p-u)(r-v)$, el determinante. Hay uno por clase y su suma de
coordenadas es mínima. La edad de un punto se obtiene con el
representante de su clase opuesta. Contar el rectángulo y quitar
su subrectángulo superior derecho da (1).

Tomaremos los siguientes histogramas. En las dos primeras filas
$2\le k\le b$. En las tres últimas se exige $b\ge i$ para $H_i$.
No se escriben los ceros finales y $d^{(m)}$ denota $m$ entradas
iguales a $d$.

| Nombre | $(p,q,r)$ | $(s,t)$ | Histograma |
|---|---|---|---|
| $A_k$ | $(3,k+1,k+1)$ | $(k+2,k+3)$ | $1,2,3^{(k-1)},1$ |
| $B_k$ | $(3,k+1,k+2)$ | $(k+3,k+3)$ | $1,2,3^{(k-1)},2$ |
| $H_4$ | $(4,b,b+2)$ | $(b+3,b+3)$ | $1,2,3,4^{(b-3)},3,2$ |
| $H_5$ | $(5,b,b)$ | $(b+2,b+3)$ | $1,2,3,4,5^{(b-4)},3,1$ |
| $H_6$ | $(6,b,b)$ | $(b+3,b+3)$ | $1,2,3,4,5,6^{(b-5)},4,2$ |

También se usarán $R$ y $[3]^2$, obtenidos marcando los múltiplos
de las dos longitudes en cada eje de una retícula rectangular.

## 3. Un patrón de siete marcas

Tome períodos $(9,0),(-2,8)$. La siguiente tabla da las edades.
En ella $x$ crece hacia la derecha e $y$ hacia abajo. Al salir
por la última fila se vuelve a la primera sumando dos a la posición
módulo nueve. Marque los ceros.

~~~text
2 1 0 4 3 2 1 4 3
4 3 2 3 2 1 0 4 3
3 2 1 4 3 2 4 3 2
2 1 0 3 2 1 3 2 1
4 4 3 2 1 0 2 1 0
3 4 3 2 4 4 3 2 4
2 3 2 1 3 3 2 1 3
1 2 1 0 2 2 1 0 2
~~~

Cada valor positivo es uno más el mínimo de los valores a su
derecha y en la fila siguiente. Esto verifica la tabla porque
siguiendo mínimos se llega a cero y ningún paso baja la edad
en más de uno. El histograma es $(7,14,21,18,12)$.

## 4. Triángulos para cualquier separación

Damos este patrón para enteros $a\ge2,\ b\ge2a$. Tiene edad
máxima a lo sumo $b+a-2$, con $q_j=(j+1)q_0$ para $0\le j<a$, y
$$
                      q_j=a(2b+h+1+j)\quad(2a-1\le j\le b-1),
             \qquad h=a\lceil b/a\rceil .                          \tag{2}
$$
Para el teorema solo usaremos $a=3,\ b\ge7$.

Use el tiempo $u=-x-y$ módulo $h+b$ y la posición $x$ módulo
$2ab$. Un paso reduce el tiempo en uno y aumenta la posición en
cero o uno. Todos los pares de residuos aparecen una vez en un
dominio fundamental. Marque lo siguiente.

* En tiempo cero, todas las posiciones múltiplos de $a$.
* En cada tiempo $s=a,2a,\ldots,h-a$, las posiciones
  $c,c+a,\ldots,c+h-s$ para $c=0,2b,\ldots,2(a-1)b$.
* En tiempo $h$, todos los múltiplos de $b$.

Dos tiempos marcados distintos están separados al menos $a$.
En una misma fila también hay separación circular al menos $a$,
pues $h-a\le b-1$. Por tanto, para $0\le j<a$ las $j+1$
predecesoras de cada marca a distancia $j$ son distintas entre
sí y de las de otras marcas a distancia menor o igual. Esto
prueba las cuentas iniciales.

Una marca en tiempo $s$ y posición $p$ alcanza, en tiempo $s+j$,
el intervalo $[p-j,p]$. Para acotar las edades escriba $D=b+a-2$.
En tiempo $0\le u<a-1$ la fila final del período anterior alcanza
todas las posiciones a distancia $b+u\le D$. Para $a-1\le u\le D$
basta la fila cero. Si $D<u<h+b$, se tiene $u\ge h$.
Tome el primer tiempo marcado $s\ge u-D$, con $j=u-s$ entre
$b-1$ y $D$. Si es $h$, los múltiplos de $b$ cubren todo.
En otro caso las posiciones se cubren, módulo $2b$, con los
dos intervalos
$$
                     [-j,h-s],\qquad [b+h-u,b].
$$
El primero proviene de $s$ y el segundo de $h$.
En efecto $b+h-u\le h-s+1$ y $2b-j\le b+1$.

Para (2) cuente en tiempo $s+j$ las posiciones cuya marca más
próxima es de tiempo $s$. No hay vuelta de período. Todas las
cuentas siguientes se hacen por bloque de $2b$ posiciones, con
los intervalos leídos módulo $2b$. La fila cero cubre todo a
distancia $j$, así que también para ella se puede usar este
módulo aunque $a$ no divida $2b$.

* La fila final aporta $2(j+1)$ por dos intervalos disjuntos.
* La fila cero aporta $2b-h-j+2a-1$. Se quita $[a-j,h-a]$,
  cubierto por la fila $a$. Las demás filas hasta $j$ están
  dentro y $j<h$.
* Cada fila intermedia $s$ aporta $2a$. De $[-j,h-s]$ se quita
  $[a-j,h-s-a]$ por la fila siguiente, usando solo la posición
  cero si es la final. Se tiene $j-a\ge a-1$, así que no hay
  huecos. Todas las filas intermedias posteriores que intervienen
  quedan dentro del intervalo menor. Si se alcanza la fila
  final, su posición cero también queda dentro. El intervalo de
  su posición $b$ empieza en $b+h-s-j>h-s$ y termina en $b<2b-j$,
  por lo que no toca el intervalo mayor.

La suma por bloque es $2b+h+1+j$. Hay $a$ bloques y se obtiene (2).

## 5. Separación

Considere la lista finita de histogramas de §§2 y 3, agregando
el del §4 para $a=3$ si $b\ge7$. Sea $w$ un funcional no positivo
en la lista y nulo en $R$. Probaremos que su restricción a $E$
es cero. Esto basta por separación, pues el cono contiene $R$,
es finitamente generado y está en $E$.

Ponga $D=b+1$ y defina
$$
 P_i=-\sum_{j=i+1}^D w_j\quad(2\le i\le D),
 \qquad T=P_{b-1}+P_b.
$$
En particular $P_D=0$. Para todo histograma $q$ de la lista,
restando $q_0R$ y sumando por partes obtenemos
$$
             \sum_{i=2}^D P_i(q_i-q_{i+1})\le q_0 T,\qquad q_{D+1}=0.       \tag{3}
$$
En efecto, $q-q_0 R$ se anula hasta el índice dos y
$w_i=P_i-P_{i-1}$ para $i\ge3$.

Los patrones $A_k,B_k$ dan, para $2\le k\le b$,
$$
              2P_k+P_{k+1}\le T,\qquad P_k+2P_{k+1}\le T.              \tag{4}
$$
Usar la primera en $k=b-1$ y la segunda en $k=b$ da
$P_{b-1}=0$. Luego $T=P_b\le0$ por la primera en $k=b$.

Para $b=3$ ya tenemos $P_2=0$. Para $b\ge4$, $H_4$ da
$-P_2+P_{b-1}+P_b\le T$, así que $P_2\ge0$.
Si $b=4$ entonces $P_3=0$ y (4) da $2P_2\le P_b$, luego todos
son cero. Si $b\ge5$, $H_5$ da
$$
       -P_2-P_3+2P_{b-1}+2P_b\le T,\qquad P_2+P_3\ge P_b .
$$
Como $2P_2+P_3\le P_b$ por (4), resulta $P_2=0$ y $P_3=P_b$.
Para $b=5$ ya se tiene $P_4=0$. Para $b\ge6$ la desigualdad de
$H_6$ da $P_2+P_3+P_4\ge P_b$, mientras que $[3]^2$ da la opuesta.
Por tanto $P_4=0$ también.

Ahora $P_2=P_4=0$ y $P_3=P_b$, incluso para $b=3$.
El patrón del §3 en (3) exige $6P_b\le7P_b$.
Concluimos $P_b=0$.

Solo falta el intervalo $5\le i\le b-2$ para $b\ge7$.
Por (4), $P_i+P_{i+1}\le0$ y la igualdad exige
$P_i=P_{i+1}=0$. El patrón del §4 en (3) da por (2)
$\sum_{i=5}^{b-2}P_i\ge0$. Sume las desigualdades de parejas
desde $i=4$ hasta $i=b-2$. Como $P_4=P_{b-1}=0$, todas tienen
que ser igualdades. Esto prueba que todos los $P_i$ se anulan,
y por tanto $w$ es cero sobre $E$ al ser nulo en $R$.
$\square$

## 6. Control auxiliar

[Programa](control_periodos_con_triples.py) y [registro](periodos_con_triples.log).
El programa no interviene en la prueba.
Se ensayaron las cinco filas de la tabla hasta el parámetro 125
inclusive, con 611 comprobaciones de distancias por clases de la
retícula. Se reconstruyó la tabla de siete marcas a partir de sus
ceros. Para el §4 se usaron dos vueltas de la recurrencia, partiendo
de la fila de tiempo $h$ y contando en la segunda. Se probaron
$2\le a\le9$ y $2a\le b\le32$, ampliando hasta $b=75$ cuando
$a=3$. Son 219 casos. Usar Python 3.12 con aserciones activas.

~~~sh
python3 -B control_periodos_con_triples.py | diff - periodos_con_triples.log
~~~
