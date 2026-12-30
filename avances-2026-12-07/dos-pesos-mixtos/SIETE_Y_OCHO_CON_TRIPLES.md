# Siete y ocho unitarios con triples

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

**Teorema candidato asistido por cómputo.** Sea $N$ de rango tres sin
lazos, con $u$ puntos de peso uno, $d$ de peso dos y $t$ de peso tres
en su simplificación, sin otros pesos. Sean $r$ el rango del dual y $h$
el vector de su complejo de independencia. Si $h_{r-2}\ge h_{r-3}$ y
$t\in\{1,2\}$, entonces $h$ es una O-sucesión pura.

Para $u\ge9$ se aplica [Tableros de dos triples o de uno](TABLEROS_DE_DOS_TRIPLES.md),
abreviado TD. Para $U=u+t\le8$ se aplican [Cuatro impares mixtos](CUATRO_IMPARES_MIXTOS.md)
y [Cinco a ocho impares](CINCO_A_OCHO_IMPARES.md), abreviado CI.
Por tanto solo quedan
$$
               (u,t)=(7,2),(8,1),(8,2).
$$

Usamos las reducciones de TD, §1. Sean $V=d+t-2\ge1$,
$W=n-4=r-1=U+2V$ y $m=u+d+t\ge11$ por el
[Corolario D](../../avances-2026-11-30/diez-clases/RESULTADO.md).
Tenemos $W\ge11$. Cada recta tiene al menos seis puntos fuera, con al
menos dos pesos distintos. Los puntos de peso impar tienen rango tres
y también los de peso al menos dos. Sea $D=h_{r-2}-h_{r-1}>0$ por
[Caída final](CAIDA_FINAL.md). Escribimos
$$
 J=h_{r-1}-h_r,\quad g=J-2D,\quad y=-g,\quad F=3h_r-h_{r-1},\quad A=F-g .
$$
Como en TD, los cortes son los $c=(w-4)_+>0$ de las rectas de masa $w$.
Escriba $B=\max c\ge t$, $T=W-B\ge7$, $l=W-\sum c\ge0$ y $o$ para
la cantidad de cortes impares. En el tablero de [Ajustes de las dos sombras](AJUSTES_DE_SOMBRAS.md),
abreviado AS, usamos el orden de su §2. Sean $H=h_{r-2}$ el área, $q$
la cantidad de cuadrados completos de dos por dos, $L=H-4q$ y
$\sigma=|o-l-(W\bmod 2)|$. Se tiene
$$
    8(q-D)=F+3g-2L,\qquad 2L\le2W+\sigma,\qquad F_0=(2L+3\sigma)/4.
$$

## 2. El tramo hasta 43

Para $11\le W\le43$ seguimos TD, §§1 a 5. El caso $J=D$ se trata allí
solo con el mínimo de seis exteriores. En el resto usamos la misma cota
para $R=J-D$ por un punto doble. Hay dos cambios en los filtros.

1. En la primera enumeración de composiciones y en el recuento de parejas
   exigimos $u+t\ge9$, $u\le8$ y $m\ge11$ en lugar de $u\ge9$.
2. En (4) de TD usamos $F+y\ge o-l+9$ por $U\ge9$. Si $y<-126$
   resulta $F\ge127-W+9>W+T-2$ y $D\le q$ por la cota de $2L$.
   La cota superior $y\le99$ de TD se conserva.

El resto de las desigualdades de TD para este cómputo usa solo las
reducciones anteriores. En particular la corrección $12(t-1)$ de su (5)
sigue siendo $12\binom t2$ y el uso de un único doble para acotar $R$ es
válido porque $d+t\ge3$.

Se recorrieron 2 124 980 listas. Quedaron 6 803 937 ternas de lista,
$D$ e $y$ después de los criterios directos. Tras la interpolación y
el recuento de parejas se requieren 140 vectores, todos con $12\le W\le16$.
La [tabla](maximales_siete_y_ocho.txt) usa el formato de TD. La búsqueda
por intercambios no interviene en la verificación. Se exige la igualdad
de los conjuntos de vectores y se cuentan todos los divisores de los
maximales. Coinciden los 2296 coeficientes.

## 3. Dos recuentos simultáneos

Para $W\ge44$ se tiene $U=10-(W\bmod 2)$. Escriba $i,j$ para el número
de puntos impares y de puntos de peso al menos dos de cada recta.
Sea $\mathcal S$ el conjunto de rectas con $i,j\ge3$. Por CI, §§1 y 2,
$$
\begin{aligned}
 F&\ge(U-2)V+l-\sum_{\mathcal S}(i-2)(j-2),\\
 A&=o-l+K,\qquad K=U(U-2)-\sum_{i\ge3}\big(i(i-2)+(i\bmod2)\big)\ge U.
\end{aligned}                                                     \tag{1}
$$
La última desigualdad es TD, (4). Si $\mathcal S$ no es vacío, escoja
allí una recta con $i=a$ máximo y $j=V+2-z$. Ponga $v=U-a$ y
$h_0=\min(a,v+1)$. Resulta
$$
   V-1\ge z\ge z_0=\max(0,6-v,\lceil(T-v)/2\rceil)
$$
por la cantidad y la masa de los exteriores. El corte elegido mide
$a+2(V-z)$. Para las restantes rectas de $\mathcal S$ se tiene
$i\le h_0$ por la intersección con la elegida y
$$
       2\sum_{\mathcal S\ \text{restante}}(j-2)
          \le 2z+v-l-o+(a\bmod2).
$$
En efecto cada corte de esas rectas mide $2(j-2)+i$ y se descuenta
uno de cada corte impar restante.

Cuando $\mathcal S$ es vacío ponga $a=2$, $v=U-2$, $h_0=2$ y use la
misma definición de $z_0$ sin exigir $z_0<V$. En ambos casos se obtiene
$$
\begin{aligned}
 f &= vV+(a-2)z_0+l-(h_0-2)
           \max(0,\lfloor(2z_0+v-l-o+(a\bmod2))/2\rfloor),\\
 F &\ge f,\qquad A\ge A_0=o-l+U,\\
 g &\ge g_0=f-o+l-U(U-2)+a(a-2)+(a\bmod2).
\end{aligned}                                                     \tag{2}
$$
En el primer caso se pudo sustituir $z$ por $z_0$ porque la expresión
para $f$ no decrece al aumentar $z$ en uno, dado $h_0\le a$.

## 4. De 44 a 65

Recorremos $44\le W\le65$, $7\le T<W$, $0\le l\le T$,
$B\bmod2\le o\le T+1-l$ con $o\equiv W-l$ módulo dos y
$2\le a<U$. Si $a\ge3$ se exige $z_0<V$. En las 1 820 929 tuplas
se comprueba por (2)
$$
                g_0\ge0,\qquad f+3g_0\ge2W+\sigma .
$$
Así $D\le q$. Si $T=7$, una recta de corte máximo deja fuera cinco
unitarios y un doble, pues los exteriores tienen al menos dos pesos.
Cada uno de esos unitarios tiene al menos $V+1$ rectas por los puntos
de peso al menos dos de la recta. Así $F\ge5V\ge W+T-2$.

Si $F\ge W+T-2$ o $A_0\ge\sigma$ se usa TD, §3, criterios 1 y 2.
Para las tuplas con $T\ge8$, $f<W+T-2$ y $A_0<\sigma$, supongamos
$F\le W+T-3$. Ponemos
$$
 p=\lceil(\sigma-A_0)/8\rceil,\quad
 H_0=\binom{W+1}2-\lfloor W/B\rfloor\binom{B+1}2-
                   \binom{(W\bmod B)+1}2.
$$
Se tiene $H\ge H_0$ concentrando los cortes hasta el máximo $B$.
Se verifican en cada tupla
$$
 \begin{gathered}
     g_0\ge 8p,\quad f+3g_0-2W-\sigma\ge24p,\quad
           2H_0-4(W+T-3)+3A_0\ge192p,\\
     \sum_{j=6,12,\ldots,\ j\le T-2}
       \max(0,\lfloor(\max(B,T-j-1)-2)/12\rfloor)\ge p.
 \end{gathered}
$$
Por tanto $q-D\ge3p$ y $8D=2H-4F+3A\ge192p$.
Usamos $p$ rectángulos de seis por doce de AS, §§3 y 5.
La última suma garantiza el espacio con protección. Como $D\ge24p$,
quedan $q-3p-D$ cuadrados libres para desarmar. La condición de coste
es $8p\ge\sigma-A$ por AS, (6), y se cumple por la elección de $p$.
Se usa $p=1$ en 273 tuplas y $p=2$ en 36.

## 5. A partir de 66

Aquí $V\ge28$. En CI, (2), el término $(U-4)V-U(U-1)$ es positivo
para $U=9,10$. Si aparece $a\ge5$, la cota que sigue a esa fórmula
sigue dando $g\ge l$ porque
$V-U-a+1-(a-4)/2\ge0$ para $a\le U-1$.

Probamos $F\ge F_0+4$ y $F\ge l+8$. Por AS, (4), basta para ambas
$$
               F\ge V+U/2+\max(l,o)+5 .
$$
- Para $a\le6$ la suma que se resta en (1) no supera
  $2(W-l-o)$, pues cada $j-2$ de la suma se cuenta dos veces en el
  corte aun descontando uno por impar. Así
  $F\ge (U-6)V-2U+3l+2o$ y basta $2V\ge2U+U/2+5$.
- Para $a\ge7$ se tiene $o+l\le2z+v+1$ y $v\le3$.
  Si $v=1$ no quedan otras rectas de $\mathcal S$, por lo que
  $F\ge V+6z+l$ con $z\ge5$. Si $v\ge2$ se tiene $h_0\le4$, por lo que
  $F\ge2V+(a-4)z+l-v-1\ge2V+3z+l-4$. Ambas cotas bastan.

Si $T=7$ vale de nuevo $F\ge5V$, que ahora alcanza $2W+T$.
Se obtiene $D\le q$ por $2L\le2W+T$ de
[Uno o dos triples](UNO_O_DOS_TRIPLES.md), (2), y se concluye por TD, §3.
Para $T\ge8$ se aplica directamente AS, §5. Ese argumento solo necesita
$W\ge66$, $g\ge0$, las dos cotas de $F$ que acabamos de probar y
$A\ge o-l+3$ de (1), además de las identidades del tablero.
Esto completa la prueba. $\square$

## 6. Comprobación

El [programa](control_siete_y_ocho_con_triples.cpp) adapta el control
de TD con los dos cambios del §2, el intervalo de $W$, el nombre de la
tabla y la función de márgenes del §4. Para reproducir el
[registro](siete_y_ocho_con_triples.log) desde el directorio de la nota
se usa C++17 con las aserciones activas.

~~~sh
c++ -O3 -std=c++17 control_siete_y_ocho_con_triples.cpp -o control_siete
./control_siete | diff - siete_y_ocho_con_triples.log
~~~
