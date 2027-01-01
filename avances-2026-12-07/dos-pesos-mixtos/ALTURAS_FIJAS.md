# Dual de pavimentación con alturas acotadas

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado y alcance

**Teorema de alturas fijas. Prueba candidata a mano.**
Fijemos un entero $k\ge1$.
Pongamos $m=k+1$ y $C(k)=(4m)^{4m}$.
Esta cota funciona simultáneamente para cada rango $r\ge1$.
Sea $M$ una matroide de rango $r$ y corrango $c\ge C(k)$.
Supongamos que todo circuito tiene tamaño al menos $r-k$.
Supongamos que todo cocircuito tiene tamaño al menos $c$.
Entonces $h(M)$ es una O-sucesión pura.

En el dual $N=M^*$, todo conjunto de tamaño $c-1$ es independiente.
Esta es la hipótesis de pavimentación sobre $N$.
Además, cada hiperplano de $N$ tiene tamaño a lo sumo $c+k$.

Las [notas de investigación, §11](../../NOTAS_INVESTIGACION.md) proponen separar alturas y usar conjuntos de Sidon.
Probamos la separación uniforme en $r$ y la pureza simultánea.
Para $k=1$ ya alcanza $c\ge3$ por [la cota por vecinos](COTA_POR_VECINOS.md).
La cota explícita permite que $k$ crezca con $c$.
Por ejemplo, alcanza $k=o(\log c/\log\log c)$ para $c$ suficientemente grande.
El teorema no resuelve el corrango tres con pesos arbitrarios.

El trabajo de [Merino y colaboradores](https://arxiv.org/abs/1008.2031) supone que $M$ es de pavimentación.
Aquí $M$ puede tener circuitos de tamaño menor que $r$.

## 2. Qué debemos quitar

Pongamos $n=c+r$.
Trabajemos en $c$ variables $x_0,\ldots,x_{c-1}$.
Sea $\mathcal M_d$ el conjunto de monomios de grado $d$.
Escribamos $P_d=|\mathcal M_d|=\binom{c+d-1}{d}$.

Sea $\rho_j$ la cantidad de hiperplanos de tamaño $c+j$.
Llamemos altura a $j$, con $0\le j\le k$.
Solo usamos alturas con $\rho_j>0$.
Entonces $j\le r-1$, pues todo hiperplano es propio.

Dos hiperplanos distintos se cortan en a lo sumo $c-2$ elementos.
En efecto, cualquier conjunto de $c-1$ elementos genera un hiperplano único.
Para dos hiperplanos distintos de alturas $j,l$ resulta
$$
 j+l\le r-2.
 \tag{1}
$$
Basta contar su unión, de tamaño al menos $c+j+l+2$.

El polinomio buscado es
$$
 H_M(t)=\sum_{d=0}^r P_d t^d
 -\sum_{j=0}^{\min(k,r-1)}\rho_j t^{r-j}\sum_{a=0}^j P_a t^a.
 \tag{2}
$$

**Prueba.** Calculemos $H_M$ sumando $t^{|I|}(1-t)^{r-|I|}$ sobre los conjuntos independientes $I$.
Todos los conjuntos de tamaño hasta $r$ darían el primer sumando de (2).
Esto sale truncando $(1-t)^r(1+t/(1-t))^n=(1-t)^{-c}$ en grado $r$.

Un conjunto dependiente de tamaño hasta $r$ tiene complemento no generador en $N$.
Ese complemento tiene al menos $c$ elementos.
Lo contiene un hiperplano único.
Un hiperplano de altura $j$ aporta por tanto
$$
 t^{r-j}\sum_{u=0}^j\binom{c+j}{u}t^u(1-t)^{j-u}
$$
a la cuenta que debemos restar.
Aquí $u$ cuenta los elementos del hiperplano que pertenecen al conjunto dependiente.
La suma tras el factor $t^{r-j}$ es la truncación en grado $j$ de
$(1-t)^j(1+t/(1-t))^{c+j}=(1-t)^{-c}$.
Esto prueba (2). $\square$

Elegiremos $\rho_j$ ápices de grado $r-j$ para cada altura $j$.
El cono de un ápice contiene todos sus múltiplos de grado hasta $r$.
Si los conos son disjuntos, quitarlos da un ideal de orden con serie (2).
Para la pureza, cada monomio conservado de grado menor que $r$ necesita un hijo conservado.
Los hijos de $u$ son $ux_i$, para $0\le i<c$.

## 3. Cantidad de ápices

Supongamos $c\ge 2(k+1)$.
Para $r<2j+2$ vale $\rho_j\le1$ por (1).
Para $r\ge2j+2$ afirmamos
$$
 \frac{\rho_j}{P_{r-j}}\le (j+1)!\left(\frac4c\right)^{j+1}.
 \tag{3}
$$

Si $r\ge c$, contemos los subconjuntos de tamaño $c-1$ de los hiperplanos.
Obtenemos
$$
 \rho_j\binom{c+j}{j+1}\le\binom{n}{c-1}.
$$
Al dividir por $P_{r-j}$ resulta
$$
 \frac{\rho_j}{P_{r-j}}
 \le \frac{(j+1)!\,n!(r-j)!(c-1)!}
 {(n-j-1)!(r+1)!(c+j)!}
 \le (j+1)!\left(\frac{n}{c(r-j+1)}\right)^{j+1}.
$$
Tenemos $n\le2r$ y $r-j+1\ge r/2$.

Si $r<c$, los complementos de dos hiperplanos distintos de altura $j$ comparten como máximo $r-2j-2$ elementos.
Contemos sus subconjuntos de tamaño $r-2j-1$.
Obtenemos
$$
 \rho_j\binom{r-j}{j+1}\le\binom{n}{r-2j-1}.
$$
Por tanto,
$$
 \frac{\rho_j}{P_{r-j}}
 \le\frac{(j+1)!\,n!(c-1)!}{(n-j-1)!(c+2j+1)!}
 \le (j+1)!\left(\frac{n}{c^2}\right)^{j+1}.
$$
Aquí $n<2c$. Esto prueba (3).

## 4. Separar alturas

Tomemos $c\ge C(k)$.
Repartamos $ms$ variables en $m$ bloques iguales de tamaño $s=\lfloor c/m\rfloor$.
Las demás variables quedan fuera de los bloques.
Numeremos los bloques de $0$ a $k$.
Escribamos $D_i(u)$ para el grado del monomio $u$ en el bloque $i$.

Solo para las alturas $j$ con $\rho_j>0$ construiremos $V_j\subseteq\mathcal M_{r-j}$.
Sus elementos son candidatos a ápices.
Pedimos dos propiedades.

1. Sea $\delta=(4m)^{-2m}$. Pedimos $|V_j|\ge\delta P_{r-j}$.
2. Conos de candidatos de alturas distintas son disjuntos.
   Tampoco contienen hijos de un mismo monomio, uno en cada cono.

### Para $r\le2k+1$

Para $V_j$ tomemos todos los monomios de grado $d=r-j$ del bloque $j$.
Tenemos $s\ge c/(2m)$ y $d\le2k+1<c$.
Por tanto,
$$
 \frac{|V_j|}{P_d}
 =\prod_{i=0}^{d-1}\frac{s+i}{c+i}\ge(4m)^{-d}\ge\delta.
$$

Dos candidatos de alturas distintas $j,l$ usan variables disjuntas.
Su mínimo común múltiplo tiene grado $2r-j-l\ge r+2$ por (1).
Si sus conos se tocaran, ese grado sería a lo sumo $r$.
Si contuvieran dos hijos del mismo padre, sería a lo sumo $r+1$.
Ambas cosas son imposibles.

### Para $r\ge2k+2$

Pongamos $b=k+2$ y $d=r-j\ge b$.
Usemos todos los monomios $u$ de grado $d$ que cumplan
$$
 D_j(u)\ge D_l(u)+b \qquad(l\ne j).
$$
En cualquier múltiplo de grado hasta $r$, la ventaja sigue siendo al menos $b-j\ge2$.
Esto distingue los conos de alturas distintas.
Además, dos hijos del mismo padre difieren a lo sumo uno en cada grado parcial.
Por tanto no pueden tener ventajas de dos en bloques distintos.

En grado $d-b$, hay al menos $P_{d-b}/m$ monomios cuyo máximo parcial ocurre en $j$.
Esto sale por simetría de los bloques, contando los empates en cada bloque correspondiente.
Al multiplicarlos por un monomio de grado $b$ en el bloque $j$, llegamos a $V_j$.

Si $d\le c$, usemos todos los $\binom{s+b-1}{b}$ multiplicadores.
Cada imagen tiene a lo sumo $\binom db$ preimágenes.
En efecto, cada multiplicador se obtiene eligiendo $b$ de sus $d$ factores lineales.
Así,
$$
 \frac{|V_j|}{P_d}
 \ge\frac{P_{d-b}}{mP_d}\frac{\binom{s+b-1}{b}}{\binom db}
 =\frac1m\prod_{i=0}^{b-1}\frac{s+i}{c+d-1-i}
 \ge\frac1m(4m)^{-b}\ge\delta.
$$
La última desigualdad usa $b=m+1$ y $m\ge2$.

Si $d>c$, usemos un solo multiplicador fijo.
La multiplicación es inyectiva y $c\ge2b$.
Resulta
$$
 \frac{|V_j|}{P_d}\ge \frac{P_{d-b}}{mP_d}
 =\frac1m\prod_{i=0}^{b-1}\frac{d-i}{c+d-1-i}
 \ge\frac1m4^{-b}\ge\delta.
$$

## 5. Elegir los ápices

Para $j=0$ coloreemos por $\sum_i i e_i$ módulo $c$.
Excluyamos un color de frecuencia mínima dentro de $V_0$.
Queda al menos la mitad de los candidatos.
Cada monomio de grado $r-1$ tiene exactamente un hijo del color excluido.

Para $1\le j\le k$, tomemos un primo $p$ con $2kc<p\le4kc$.
Existe por el postulado de Bertrand.
Definamos
$$
 w_i=(i,i^2,\ldots,i^j)\in\mathbb F_p^j,\qquad
 w(u)=\sum_i e_i w_i.
$$
La suma de $s$ etiquetas, con $s\le j$ fijo, determina el multiconjunto de índices.
En efecto, las identidades de Newton dan las funciones simétricas elementales de los índices.
Podemos dividir por $1,\ldots,s$ porque $p>j$.
Así conocemos el polinomio mónico con esas raíces, incluidas las repeticiones.
Los índices son distintos módulo $p$.

Para cada altura positiva elijamos una sola clase de color de frecuencia máxima en $V_j$.
Contiene al menos $\delta P_{r-j}/(4kc)^j$ candidatos.

En ambas reglas tenemos suficientes candidatos.
Cuando $r\ge2j+2$, basta pedir para cada $j=0,\ldots,k$ que
$$
 (j+1)!(4/c)^{j+1}\le\frac{\delta}{2(4kc)^j}.
$$
En efecto, (3) acota la fracción pedida por el lado izquierdo.
La desigualdad vale porque
$$
 2\delta^{-1}(j+1)!\,4^{j+1}(4k)^j
 \le 2(4m)^{2m}(4m)^m(4m)^{m-1}
 \le C(k)\le c.
$$
Si $r<2j+2$, basta un solo ápice.
Con $j\ge1$, la clase más frecuente es no vacía.
Con $j=0$ tenemos $P_r\ge c\ge2/\delta$.

De los candidatos retenidos elijamos $\rho_j$ ápices distintos.
Sus conos son disjuntos para cada altura.
Para $j=0$ es inmediato.
Para $j\ge1$, supongamos que $av=bv'$ pertenece a dos conos de la misma altura.
Los ápices $a,b$ tienen igual color.
Por tanto $v,v'$ tienen el mismo color y el mismo grado, a lo sumo $j$.
La unicidad de las sumas da $v=v'$ y luego $a=b$.
Esto incluye el grado cero, con ambos monomios iguales a uno.
La sección 4 separa alturas distintas.

## 6. Pureza

Supongamos que conservamos $u$ de grado menor que $r$ y quitamos todos sus hijos.
Por la separación, los conos que los contienen tienen la misma altura $j$.
La regla del color excluido descarta $j=0$.

Tomemos $j\ge1$ y escribamos $ux_i=a_i v_i$ para cada $i$.
Aquí $a_i$ es un ápice.
Todos los $v_i$ tienen un mismo grado $s\le j$.
Ningún $v_i$ es divisible por $x_i$, pues entonces $a_i$ dividiría a $u$.
Si $s=0$, todos los hijos son ápices.
Es imposible porque sus colores son distintos.

**Lema de los sobrantes.** Los monomios $v_i$ son coprimos dos a dos.
En efecto, para $i\ne l$,
$$
 w(v_i)+w_l=w(v_l)+w_i,
$$
porque los ápices tienen el mismo color.
Si hubiera una variable común, cancelémosla.
Queda una igualdad entre sumas de $s\le j$ etiquetas por lado.
La unicidad obliga a que $x_i$ divida a $v_i$, contradicción.

Hay $c$ monomios $v_i$ de grado positivo sobre $c$ variables.
Por el lema, $v_i=x_{f(i)}^s$ para una permutación $f$.
La primera coordenada del color implica
$$
 s f(i)-i=\text{constante}\pmod p.
$$
Estos enteros están entre $-(c-1)$ y $s(c-1)$.
El intervalo tiene longitud $(s+1)(c-1)<p$, pues $s\le k$.
La constante es entonces la misma como entero.
Como $f$ es una permutación, $s f(i)$ tiene amplitud $s(c-1)$.
La igualdad exige amplitud $c-1$.
Por tanto $s=1$.
La única traslación que permuta $0,\ldots,c-1$ es la identidad.
Esto contradice $x_i\nmid v_i$.

Cada monomio conservado de grado menor que $r$ tiene un hijo conservado.
El ideal es puro y (2) da su serie. $\square$

## 7. Límites y control

**Intento insuficiente.** Exigir todas las variables en el bloque propio sirve para rango acotado.
Para $c$ fijo, la fracción de monomios disponible tiende a cero cuando $r$ crece.
La ventaja en grado parcial permite conservar una fracción positiva uniforme en $r$.

La cota $C(k)$ es suficiente y crece con rapidez.
No da una cota útil para $c$ pequeño.
Tampoco cubre todos los duales de pavimentación.

[Revisión independiente de IA en dos vueltas](REVISION_ALTURAS_FIJAS.md).
[Programa](control_alturas_fijas.py) y [registro](alturas_fijas.log).
El control verifica ejemplos de las dos separaciones, el coloreo y la pureza.
Usa perfiles numéricos sin suponer que provienen de matroides.
Los ejemplos prueban las reglas locales fuera de la cota suficiente.
El control no interviene en la prueba.
