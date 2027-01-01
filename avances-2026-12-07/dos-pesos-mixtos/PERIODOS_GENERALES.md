# Períodos generales para cada rectángulo

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado

Usamos el plano entero con pasos a la derecha o hacia arriba. La
edad de una celda es su distancia mínima a una marca. Tomamos
conjuntos no vacíos de marcas periódicos en los dos ejes. Sea $q_j$
el número de celdas de edad $j$ en un dominio fundamental de una
retícula de períodos. Escribimos $q(z)=\sum q_j z^j$ y
$[a]=1+z+\cdots+z^{a-1}$. Podemos pasar a períodos rectangulares
comunes multiplicando cada histograma por un entero positivo.

**Teorema candidato a mano.** Dados enteros $2\le a\le b$, sean
$$
          L=a+b,\qquad D=L-2,\qquad R=[a][b].
$$
Existe una lista finita de patrones periódicos de edad máxima a
lo sumo $D$ con histogramas en
$$
 E=\{q\in\mathbb R^{D+1}: q_j=(j+1)q_0\quad(0\le j<a)\}
$$
tal que $R$ es interior al cono de sus histogramas relativamente a
$E$. Equivalentemente, $R/(ab)$ es interior a la envolvente convexa
de los histogramas normalizados por área, en la sección de área uno.

Las igualdades de $E$ piden que las predecesoras a distancia menor
que $a$ de las distintas marcas no se superpongan. En efecto,
cada marca tiene $j+1$ predecesoras a distancia $j$. Para contarlas
se puede tomar un rectángulo de períodos suficientemente grande.

La prueba usa dos construcciones de
[Períodos con triples](PERIODOS_CON_TRIPLES.md), §§2 y 4.
El §2 de esta nota da un patrón de cuatro marcas que fuerza
una identidad de duplicación en un grupo cíclico finito. Los
bordes de un tablero y la realización entera quedan fuera del teorema.

## 2. Cuatro marcas y un cuadrado que se descuenta

Para $1\le u\le a/2$ entero hay un patrón con histograma
$$
                      Q_u=4[a]^2-z^a[u]^2.                            \tag{1}
$$
En particular, su mayor edad es a lo sumo $2a-2$ y $Q_u\in E$.

Ponga $w=2a+u,\ h=2a-u,\ c=a-2u$. Tome períodos
$U=(w,0)$ y $V=(-c,h)$. Marque las clases de
$$
        A=(0,0),\quad B=(-a,u),\quad C=(u,a-u),\quad J=(u-a,a).
$$
Estas cuatro marcas son distintas módulo la retícula. Sus
ordenadas están entre cero y $h-1$ y solo las dos intermedias
pueden coincidir, en cuyo caso sus abscisas difieren en $a+u<w$.

Para cada clase del plano elija un destino entre las marcas
alcanzables. Minimice la suma del desplazamiento no negativo
$(i,j)$ y en caso de empate minimice $i$. Si otra marca está
a desplazamiento $(v_1,v_2)$ del destino elegido, con
$v_1+v_2<0$, es imposible que $i\ge-v_1$ y $j\ge-v_2$.
La tabla da pares prohibidos y el destino mejor que impide
cada par. Al prohibir un par se prohíbe todo su cuadrante superior.

| Destino elegido | Pares prohibidos | Destinos mejores en ese orden |
|---|---|---|
| $A$ | $(0,a),(u,a-u),(a,0)$ | $C-V,J-V,B$ |
| $B$ | $(0,a),(a,0)$ | $J-V,C-U$ |
| $C$ | $(0,h),(u,a-u),(a,0)$ | $C-V,A,J$ |
| $J$ | $(0,a),(u,a-u),(a+u,u),(h,0)$ | $A,B,C-U,C-U+V$ |

Es suficiente tomar un representante de cada destino porque los
demás trasladan toda la tabla. Por ejemplo respecto de $J$,
$C-U+V$ está a desplazamiento $(-h,2a-2u)$, de suma $-u$.

Contemos los desplazamientos no prohibidos con peso $z^{i+j}$.
Para $A$ obtenemos $[a]^2-z^a[u][a-u]$ y para $B$ obtenemos
$[a]^2$. En $C$, respecto de $A$, se agrega el rectángulo de
ancho $u$ en las alturas desde $a$ hasta $h-1$. Por tanto también
se obtiene $[a]^2$. Para $J$, respecto de $A$, se agregan
$$
              z^a[u][a-u]+z^{a+u}[a-2u][u],
$$
con $[0]=0$. La suma de las cuatro cuentas da (1) por
$[a-u]=[u]+z^u[a-2u]$.

Cada clase del plano determina así una pareja de destino y
desplazamiento no prohibida. La asignación es inyectiva porque
la pareja determina la clase de partida. Al evaluar (1) en uno,
el número de parejas no prohibidas es $4a^2-u^2=wh$, el número
de clases. Por tanto se usan todas y (1) es exactamente el
histograma buscado.

## 3. La lista y los funcionales de soporte

Incluya $R$, los patrones de (1), todos los rectángulos $[p][q]$
con $p,q\ge a$ y $p+q\le L$, y los patrones de histograma
$$
        \frac{1-z^p-z^q-z^r+z^s+z^t}{(1-z)^2},\qquad
        a\le p,q,r\le \min(s,t),\quad s,t\le L,\quad p+q+r=s+t.      \tag{2}
$$
Los rectángulos se obtienen con retículas rectangulares.
Si en (2) se pueden cancelar un término positivo y uno negativo
queda un rectángulo de la lista. En otro caso se aplica el §2
de Períodos con triples. En todos los casos la edad máxima es a
lo sumo $D$, y los coeficientes de (2) hasta $a-1$ son $1,2,\ldots,a$.

Si $b>2a$ incluya también el patrón del §4 de Períodos con triples,
cuyo histograma $T$ satisface
$$
 T_j=(j+1)T_0\quad(0\le j<a),\qquad
 T_j=a(\lambda+j)\quad(2a-1\le j\le b-1)                            \tag{3}
$$
para una constante $\lambda$. También tiene edad máxima a lo sumo $D$.

Sea $w$ un funcional no positivo en la lista y nulo en $R$.
Basta mostrar que su restricción a $E$ es cero, por separación
en dimensión finita y por ser el cono finitamente generado.
Para $0\le k\le L$ defina
$$
 F(k)=\sum_{j=k}^D(j-k+1)w_j.
$$
Para un histograma $q$, $w\cdot q$ se obtiene aplicando $F$
linealmente a los exponentes del numerador $(1-z)^2 q(z)$,
pues $1/(1-z)^2$ tiene coeficientes $j+1$.
En particular $F(L)=F(L-1)=0$.

Para $0\le i\le b$ ponga
$$
 d_i=F(L-i)+ci,\qquad c=-F(L-a)/a,\qquad B=d_b .
$$
Así $d_0=d_a=0$. Por (2), restando el valor cero de $w$ en $R$,
$$
                 d_x+d_y+d_z-d_l-d_m\ge B                         \tag{4}
$$
si $x,y,z,l,m$ son enteros no negativos con
$$
        x,y,z\le b,\qquad \max(l,m)\le\min(x,y,z),\qquad
        x+y+z=L+l+m.
$$
Aquí $z$ es un índice. En efecto, tome los tres exponentes
$L-x,L-y,L-z$ y los dos $L-l,L-m$ en (2). El término lineal de
la normalización se cancela en la comparación con los exponentes
$a,b,L$ de $R$.

## 4. Dos intervalos de índices y la duplicación

Escriba una elección en (4) como $(x,y,z\mid l,m)$.
Para $0\le i\le a$, las dos elecciones
$$
                (b,i,a-i\mid 0,0),\qquad (b,a,a\mid i,a-i)
$$
dan $d_i+d_{a-i}=0$. Además, para $0\le j\le i\le a$,
$(b,a,i\mid j,i-j)$ da
$$
                           d_i\ge d_j+d_{i-j}.                        \tag{5}
$$

La elección $(b-i,i,a\mid 0,0)$ da $d_{b-i}\ge B-d_i$.
Por otra parte $(b,b,b\mid b-i,b-a+i)$ da
$d_{b-i}+d_{b-a+i}\le2B$. Al sumar las dos cotas inferiores
con índices $i$ y $a-i$ se obtiene exactamente $2B$.
Así
$$
                   d_{b-i}=B-d_i\qquad(0\le i\le a).                 \tag{6}
$$

En particular $d_{b-a}=B$, de donde
$$
       w\cdot\big([a]^2-R\big)
       =-F(a)+F(2a)+F(b)-F(L)
       =-d_b+d_{b-a}+d_a-d_0=0 .
$$
Para $1\le u\le a/2$, (1) y (6) dan
$$
\begin{aligned}
 0&\ge w\cdot\big(Q_u-4[a]^2\big)\\
  &=-F(a)+2F(a+u)-F(a+2u)\\
  &=-d_b+2d_{b-u}-d_{b-2u}=d_{2u}-2d_u .
\end{aligned}
$$
Por (5) hay igualdad. Usando $d_{a-i}=-d_i$ y $d_a=d_0=0$,
la identidad se extiende a todo el grupo de residuos módulo $a$.
En efecto, si $i>a/2$ se aplica la igualdad a $u=a-i$.
Tenemos $d_{2i\bmod a}=2d_i$ para $0\le i<a$.
Iterar la duplicación daría valores sin cota si algún $d_i$
fuera no nulo. Como el grupo es finito,
$$
               d_i=0\quad(0\le i\le a),\qquad
               d_i=B\quad(b-a\le i\le b).                          \tag{7}
$$

## 5. El intervalo central

Si $b\le2a$, los dos intervalos de (7) se tocan o se superponen.
Así $B=0$ y todos los $d_i$ se anulan. Para $b>2a$ usamos primero
la elección $(b,i,i\mid i,i-a)$ en (4), que da
$$
                        d_i\ge d_{i-a}\qquad(a\le i\le b).
$$
En cada clase módulo $a$ se empieza en cero y se termina en $B$
por (7). Por tanto $0\le d_i\le B$.

En todos los casos $d_1=0$ implica $c=0$ porque $F(L-1)=0$.
Así $F(k)=B$ para $a\le k\le2a$ y $F(k)=0$ para $b\le k\le L$.
En el caso $b>2a$ resulta
$$
       w_j=F(j)-2F(j+1)+F(j+2)=0
       \quad\text{para } a\le j\le 2a-2\ \text{o}\ b\le j\le D .
$$
En los índices restantes de $a$ a $D$ se tiene
$$
           \sum_{j=2a-1}^{b-1}w_j=F(2a-1)-F(2a)=0,\qquad
           \sum_{j=2a-1}^{b-1}j w_j=F(2a-1)=B .
$$
La segunda igualdad usa la primera para quitar el término constante
en el peso $j-(2a-1)+1$. Hasta el índice $a-1$ la contribución al
funcional en $R$ es cero porque a partir de $a$ solo podrían
contribuir los índices del intervalo central y allí $R_j=a$ es
constante. En consecuencia también es cero la contribución inicial
en $T$, por la primera identidad de (3).
La segunda identidad de (3) da entonces $0\ge w\cdot T=aB$.
Se sigue $B=0$ y todos los $d_i$ se anulan.

Ya para todo $b$ tenemos $F(k)=0$ de $a$ a $L$. De ahí
$w_j=0$ de $a$ a $D$. Como $w\cdot R=0$, el funcional también se
anula en la parte inicial de cada vector de $E$. Esto concluye
la prueba. $\square$

## 6. Control

[Programa](control_periodos_generales.py) y [registro](periodos_generales.log).
El programa no interviene en la prueba.
Se comprobaron las 576 elecciones de $(a,u)$ para $2\le a\le48$
mediante distancias en el toro y reconstrucción de las regiones
del §2. Para $2\le a\le b\le14$ se descartaron por aritmética
racional exacta los funcionales de soporte no nulos en $E$,
usando la lista completa y las frecuencias del patrón triangular
cuando corresponde. Son 91 pares. El control requiere Python 3.12,
z3-solver, el programa de Períodos con triples y aserciones activas.

~~~sh
python3 -B control_periodos_generales.py | diff - periodos_generales.log
~~~
