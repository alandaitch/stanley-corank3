# Dos caídas y una recta con seis o siete exteriores

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado candidato a mano

Sea $N$ de rango tres sin lazos. Sus clases paralelas, llamadas puntos, tienen tamaños uno, dos o tres. Hay al menos un triple y $u\ge5000$ unitarios. Denotemos por $h$ el vector de los independientes de $N^*$ y por $r$ su rango. Supongamos $h_{r-2}\ge h_{r-3}$ y que alguna recta $A$ deja fuera $s=6$ o $s=7$ puntos. Entonces $h$ es una O-sucesión pura.

Conservamos la notación de [Tres pesos](TRES_PESOS_DOS_CAIDAS.md), abreviada TP, y [Triples colineales](TRIPLES_COLINEALES_DOS_CAIDAS.md), abreviada TC. Sea $n$ la suma de pesos, $W=n-4$ y $k=n-w_A$, donde $w_A$ es la masa de $A$. En particular $6\le k\le21$. Tenemos
$$
 T=h_r,\quad D=h_{r-2}-h_{r-1},\quad J=h_{r-1}-h_r,\quad
 g=J-2D,\quad \Lambda=T-D.
$$
Ponemos $F_i=\sum_{p:a_p=i}(f_p-1)$, donde $f_p$ cuenta las rectas por $p$. Se tiene $F_1=2T-J$, $2\Lambda=F_1+g$ y $g\ge-F_3$. Para $c_L=(w_L-4)_+$, el supuesto sobre $h$ equivale a $\sum c_L\le W$, luego $\sum_{L\ne A}c_L\le k$.

En el tablero de TP dejamos a la derecha el intervalo de $A$. Hay $k$ columnas y las primeras $W-k$ filas están completas. El tablero tiene $T+D+J$ celdas y por encima del rectángulo completo quedan a lo sumo $k^2$. Una marca es una celda de edad cero. La edad de cada celda es la distancia mínima a una marca por pasos hacia arriba o a la derecha. Basta obtener $D$ edades dos y $J$ edades uno, con las demás celdas marcadas.

Denotemos por $v,b',t'$ los números de unitarios, dobles y triples exteriores. Sean $t$ los triples totales y $t_L$ los de $L$. Escribamos
$$
                \tau=1-t+\sum_L(t_L-1)_+,\qquad
                R=\#\{L:t_L=0,\ w_L\ge3\}.
$$
Las fórmulas de TP y TC dan
$$
         D=\sum_{L\not\ni p}(w_L-3)_+\quad(p\text{ triple}),
         \qquad D-J=\tau-R.                                       \tag{1}
$$
Si los triples tienen rango a lo sumo dos, $\tau=0$. En otro caso, por (7) y (8) de TP,
$$
                    D\ge66\tau,\qquad \tau\le v+4.                \tag{2}
$$
Esas cuentas no usan una cota de exteriores. La recta $A$ tiene la mayor cantidad de unitarios porque contiene $u-v$ y cualquier otra contiene a lo sumo $v+1$.

## 2. Una pieza de ancho ocho

En $\{0,\ldots,7\}\times\{0,\ldots,23\}$ tome
$$
 H=\{(x,y):0\le x<6,\ 0\le y<22,
       (8-x-7y)\bmod16\in\{3,4,5,9,12,15\}\}.
$$
Deje sin marcar $H\cup(H+(1,0))\cup(H+(0,1))$. Como en el §3 de TP el patrón procede de residuos módulo dieciséis. Las edades, de arriba abajo, son

~~~text
00000000
11100000
22210000
21021000
21002100
02100210
00211210
10022210
21121000
02221000
12102100
22100210
00210000
10021100
21002210
02112100
00222100
11210210
22210000
21021000
21002100
02100210
00211210
00022210
~~~

Cada uno ve de inmediato un cero y todo dos tiene las dos sucesoras dentro de la pieza, ambas positivas y alguna igual a uno. Al contar se obtienen $50$ celdas de edad dos y $49$ de edad uno. No dependen de las marcas externas.

Para $p=(D-J)_+$ se tiene $D\ge50p$ por (1) y (2). Si $k\ge8$, basta
$$
                  T-J\ge (24k-148)p+5k+k^2.                       \tag{3}
$$
En efecto, reservemos en el rectángulo inferior $24p$ filas para las piezas, una por cada 24 filas. Empleemos después $q=D-50p$ columnas de tres en franjas de borde del §3 de TP y $l=J-D+p$ dominós verticales. Para las franjas basta reservar $3q+3k$ celdas en filas completas y terminar la última franja junto al borde derecho. Para los dominós bastan $2l+2k$ celdas. El total es a lo sumo $D+2J+(24k-148)p+5k$. Por (3) quedan disponibles las filas que se necesitan. Marquemos todos los sobrantes. El número de edades dos es $50p+q=D$ y el de edades uno es $49p+q+l=J$.

## 3. Hay un triple exterior

Supongamos $t'\ge1$, por lo que $k\ge8$. Cada punto de $A$ de peso al menos dos forma con ese triple una recta de masa al menos cinco. Son rectas distintas y no son $A$. En consecuencia
$$
                  |A|-(u-v)\le k.
$$
La cuenta de pares exteriores del §7 de TP da
$$
 F_1\ge (u-v)s-\binom s2+v(|A|-1),\qquad
 T\le |A|s-s+\binom s2 .
$$
Se deduce
$$
                 T-J=F_1-T\ge v(u-v-1)-ks-s^2
                            \ge v(u-8)-196.                       \tag{4}
$$

**Caso $v\ge1$.** Por (1) y (2), $p\le v+4$. El miembro derecho de (3) es a lo sumo $356(v+4)+546$, menor que $v(u-8)-196$. Vale el criterio del §2.

**Caso $v=0$ y $b'\ge1$.** Fijemos un doble exterior y un triple exterior. Cada uno forma parejas ordinarias con al menos $u-s$ unitarios de $A$. En efecto, cada excepción utiliza algún otro punto exterior y las excepciones para un mismo punto fijado no pueden utilizar el mismo. Las parejas ordinarias del doble dan $R\ge u-s$. Por tanto $J-D=R-\tau\ge u-s-4$.

Si $t\ge2$, use en la fórmula de $D$ de (1) un triple distinto del exterior fijado. Las parejas ordinarias de ese exterior con unitarios de $A$ dan $D\ge u-s$. Con $x=\min(D,J-D)$, de (4) se sigue
$$
                   T-J+x/2\ge-196+(u-s-4)/2\ge k^2+7k .
$$
Basta el criterio (5) de TC. En él solo se usan $J\ge D$, $k\ge8$ y el tablero, sin exigir colinealidad de los triples.

Si $t=1$, tenemos $F_3\le W$ y $F_1\ge6u-21$. Como $W\le u+60$, valen (3) de TC para $g\ge0$ o (4) de TC para $g<0$. En efecto, $\Lambda\ge(F_1-W)/2$ y $3\lceil W/k\rceil\le W-k$.

**Caso $v=b'=0$.** Los $s$ exteriores son triples. Son colineales. Para verlo supongamos que tienen rango tres y sumemos sobre las rectas por al menos dos exteriores. Si una contiene $j$ exteriores, su coste $c_L$ es al menos $3j-4\ge2(j-1)$. Por el argumento de conexión de (5) de TP aplicado solo a los exteriores, la suma de $j-1$ es al menos $2s-3$. Así $3s=k\ge4s-6$. Solo cabe igualdad con $s=6$. Esto obliga a que todas las rectas consideradas tengan exactamente dos exteriores. Pero entonces la suma de $j-1$ sería $\binom62>2s-3$.

Sea $P$ su recta. Cuesta al menos $3s-4$, de modo que fuera de $A,P$ queda presupuesto a lo sumo cuatro. Si en $A\setminus P$ hubiera un punto de peso al menos dos, sus $s$ rectas con los exteriores serían distintas y costarían al menos una unidad cada una. Resulta imposible. Por tanto $A\setminus P$ consta solo de unitarios y $P\setminus A$ solo de triples. Se aplica el tablero explícito del §4.4 de TC, válido sin cambios para $s=6,7$.

## 4. Todos los triples están en la recta

Ahora $t'=0$. Retiremos dobles de $A$ mientras haya más de $\binom s2$ de ellos. Se puede elegir uno cuyas demás rectas sean ordinarias, porque cada punto afectado por una recta no ordinaria fuera de $A$ utiliza un par exterior diferente. Si hay un doble exterior, por el presupuesto se tiene $t\le k$, pues sus rectas con los triples son distintas y cuestan al menos uno cada una. Si no lo hay, todos los exteriores son unitarios y podemos retirar triples mientras haya más de $\binom s2$ de ellos, con la misma regla de parejas.

Cada retirada baja $W$ y $c_A$ en la misma cantidad, sin modificar otros intervalos positivos, pues todas las demás rectas del punto pesan a lo sumo cuatro. Se mantiene al menos un triple, de modo que $D\ge0$ por (1). Las restituciones son las de TC, §§3 y 4.1. Para el doble se agrega una franja de dos filas con un cuadrado por doble exterior y un dominó por unitario exterior. Para el triple se agrega una franja de tres filas con todas las celdas de la fila superior marcadas. En ambos casos se conserva el extremo derecho del intervalo de $A$ y cada celda de edad dos tiene protegidas sus sucesoras.

En el caso reducido hay a lo sumo 21 dobles en $A$ y $t\le21$. Por ello
$$
 W\le u+115,\qquad F_1\ge6(u-7)-21,\qquad F_3\le t s\le147.
$$
Si $g\ge0$ basta (3) de TC. Si $g<0$, de $-g\le147$ y $\Lambda\ge(F_1-147)/2$ se sigue (4) de TC. Allí basta $k\ge6$ pues se usan las hipótesis explícitas de (4) y no el cociente de dos por $\lfloor k/2\rfloor$ de (5). Esto completa el argumento. $\square$

## 5. Corolario para cualquier número de exteriores

**Corolario candidato asistido por cómputo por sus antecedentes.** Sea $M$ una matroide de corrango tres. Quite primero sus colazos y escriba $M_0$ para el resultado. Entonces $N=M_0^*$ tiene rango tres y no tiene lazos. Sean $n$ el número de elementos restante, $r=n-3$ y $h$ el vector de los independientes de $M_0$. Si en $N$ hay al menos $10^{15}$ clases paralelas de un solo elemento y
$$
                          h_{r-2}\ge h_{r-3},
$$
el vector $h$ es una O-sucesión pura. Se admiten todas las demás multiplicidades enteras positivas, sin condición sobre los exteriores. Volver a colocar los colazos de $M$ agrega únicamente ceros finales a la lista. El polinomio realizado no cambia.

En efecto, las condiciones de tamaño y de los últimos grados se comprueban **después** de quitar los colazos. Por [Diferencias](DIFERENCIAS.md), §2, la desigualdad indica crecimiento débil hasta el grado $r-2$, con a lo sumo dos caídas finales. Aplicamos los resultados en el orden siguiente.

1. Si $h_{r-1}\ge h_{r-2}$, se aplica [Caída final](CAIDA_FINAL.md), §1, para pesos arbitrarios.
2. Si algún peso es al menos cuatro, la consecuencia del §1 de [Cuadrados por rayos](CUADRADOS_RAYOS.md) se aplica bajo la desigualdad del corolario. En efecto fuera del punto de ese peso no hay rectas de masa mayor que cuatro.
3. Si alguna recta deja hasta cinco puntos fuera, se aplica el [resultado para cinco exteriores](../RESULTADO.md#1-conjetura-a-literal-hasta-cinco-exteriores) del proyecto, para todos los pesos y sin cota de puntos sobre la recta.
4. Para pesos uno y dos vale [Dos caídas con unitarios](DOS_CAIDAS_UNITARIOS.md), §1, porque quedan al menos seis exteriores por recta y se tiene $h_{r-2}\ge h_{r-1}$.
5. Solo quedan pesos de uno a tres con algún triple. Si alguna recta tiene seis o siete exteriores usamos los §§1–4 presentes. Si todas tienen ocho o más, usamos TP cuando los triples tienen rango tres y TC cuando tienen rango a lo sumo dos. Los umbrales del texto original de ambas notas son suficientes.

Esto agota los casos bajo las hipótesis del corolario. La parte nueva del razonamiento no comprueba otra vez las verificaciones finitas requeridas por los resultados de los tres primeros puntos. El corolario no cubre automáticamente el crecimiento de la población total cuando los unitarios permanecen acotados.

## 6. Comprobación local

[Programa](control_seis_y_siete_exteriores_dos_caidas.py) y [registro](seis_y_siete_exteriores_dos_caidas.log). Se requieren también los dos controles de [TP](control_tres_pesos_dos_caidas.py) y [TC](control_triples_colineales_dos_caidas.py) en el mismo directorio. Se usó Python 3.12.16 con las aserciones activas.

~~~sh
python3 -B control_seis_y_siete_exteriores_dos_caidas.py
~~~

El programa contrasta la tabla del §2 con sus residuos y verifica las dos sombras. También prueba ocho geometrías de ancho ocho o nueve, con entre cero y tres piezas por tablero. Añade los cuatro tipos de intersección de dos rectas, controles de las restituciones y del criterio (3) de TC. Las comprobaciones locales son en tamaños menores que el umbral del enunciado. Se compararon 2946 coeficientes y 15369 maximales en 36 ideales, mediante conteo de subconjuntos generadores por cardinalidad y divisores en tres variables. La prueba de los §§1–4 no depende de estos ejemplos.
