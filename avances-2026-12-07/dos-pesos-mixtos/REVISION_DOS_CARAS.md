# Revisión de las dos caras y del ejemplo de diez puntos

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen.** No encontré un error en [DOS_CARAS_GRANDES](DOS_CARAS_GRANDES.md), incluido el corolario de su §5, ni en [C2_DIEZ](C2_DIEZ.md). Revisé ambos verificadores y escribí controles propios. La §5 de esta revisión da además una construcción para el caso de dos rectas que se cortan y cubren todos los puntos. La revisión pertenece a la misma familia de modelos.

## 1. El interior y las dos cotas

Contrasté las fórmulas con [BANDAS](BANDAS.md), la [pila virtual con espesores](../../avances-2026-11-28/estrategia/PROPUESTA.md), [D′](../../continuacion-2026-11-27/informe.md), [CARA_RESERVADA](CARA_RESERVADA.md), [PISOS_CARA](PISOS_CARA.md) y [CARA_COMPLETA](CARA_COMPLETA.md).

En grado $i$ las dos caras ocupan $2i+1$ lugares. Si $K\le v-2$, coinciden con la serie pedida en grados cero y uno. Los puntos restantes tienen $y,z\ge1$. Restar $(0,1,1)$ da el interior de parámetro $N=v-2$. Todo sucesor de un punto interior está en el interior. En sentido inverso, los descensos que abandonan la pieza trasladada quedan en las caras. La serie residual y los casos de cero o una recta larga son correctos, incluido el interior vacío.

**(D).** El área del tablero pasa de $\binom v2-\binom K2$ a $\binom{v-2}2-\binom K2$. Se pierden $2v-3$ casillas sin cambiar la demanda. El margen pasa de $L-1$ a $L-2v+2$. En el Lema 3 de D′ se usa $i\ge2$, por lo que $2-iB\le0$ para $B\ge1$. Al tener $k\ge J$ también se aplica el argumento de filas de CARA_RESERVADA, incluido $k=J$. En ese borde un fallo con dos filas libres de largo máximo exigiría al menos $k+1-z>p$ filas, donde $p$ es el número de niveles activos y $z\le J-p$ cuenta reservas previas. Con una sola se conserva la fórmula del área para largos libres distintos.

**(E).** Un piso de suma $W$, espesor $r$ y $h$ doses da, para masas mayores que $i\ge2$, un aporte de uno si $i<r$, $W-h$ si $i=r$, $h$ si $i=r+1$ y cero en adelante. Sale del numerador por partes de la pila virtual. La suma ponderada de los aportes es $rW+\binom r2+h-1$. Por eso cada piso gana $h-1$. En los índices $2j,2j+1$ se resta también una unidad por cada piso posterior. Las partes de tamaño a lo sumo dos aseguran la ventana de cortes. En (E) se pide $t_{2d+1}>0$, lo cual implica $B_{2d+1}>0$ y $J\ge2d$.

Para los niveles tocados, desde la primera ronda con oferta menor que $k$ hay a lo sumo $k+i-1$ filas. Si el nivel $i$ continúa con demanda positiva tras $c$ de esos pagos, aún se necesitan $i+1$ filas en la ronda actual. Así $(c+1)(i+1)\le k+i-1$. La diferencia $t_i-c$ sigue siendo positiva. Para los demás niveles, con $B=B_{i+1}$, si $B\le2$ la demanda no supera $2K\le k$. Si $B\ge3$, $iB\ge3(2d+2)\ge2+d(d+1)$ para los cuatro valores de $d$. Esto absorbe el acortamiento del tablero. Los Lemas 2 y 3 y la Proposición 4 de D′ se aplican con esas estimaciones. El anidamiento y el conteo de los pisos finos solo necesitan los tamaños desde dos en adelante.

## 2. El tramo desde 4096

La falla de (D), junto con $J(J+1)\le L-J-3$, implica $L<5v$. Al comparar la cota inferior de cruces y la superior de (D) se obtiene $(q-2)K<q^2+q/2-3$. Como $q\ge3$, vale $K\le q+4$. Así $K^2\le(L-1)(v-1)/q<10v(v-1)/(v-4)<12v$ en el rango pedido.

Desde $v=4096$, $\sqrt{12/v}<0{,}06$. Luego $K^2<5v/0{,}94$ y $\sqrt{5/(0{,}94v)}<0{,}04$. Resulta $q>0{,}96v$. Incluso $k\ge q-22>2K$.

- Si $L\ge3v$, dos pisos dan $M=L-v-6-\epsilon$. Se obtiene $2M-k-J(J+1)\ge L-3v+K+J-1-2\epsilon\ge0$.
- Si $L<3v$, cuatro pisos dan $M=L-26-2\epsilon$. Se tiene $K(K-1)>(v-1)/3\ge1365$, luego $K>36$. Se obtiene $2M-k-J(J+1)\ge L-v+K+J-27-4\epsilon>0$.

Revisé la estimación de incidencias de PISOS_CARA, §1. El núcleo de la traspuesta tiene dimensión al menos $v-t$. En una base ortonormal, cada vector de ese núcleo aporta al menos $q^2$ a la suma de cuadrados de las entradas de $D$. Con $q>0{,}96v$, los factores $5(5/0{,}94+1)/0{,}96^2$ y $3(3/0{,}96+1)/0{,}96^2$ son menores que 37 y 14 respectivamente. La desigualdad estricta permite excluir una recta mayor sin perder otra unidad. En el primer tramo bastan $v/2-223>v/3$ y $v/2-741>v/5$. En el segundo bastan $v/2-87>v/3$ y $v/2-1011>v/5$. Valen en 4096 y la diferencia crece. Esto da (E).

## 3. Verificación independiente de 200 a 4095

Programé un barrido en C++ con enteros de 64 bits. En el primer recorrido usé $K\le q+4$ y $K^2q\le(5v-2)(v-1)$. Acoté $L$ inferiormente por $v$, por pares ordenados y por $K^2q\le(L-1)(v-1)$. Para cada número de pisos calculé un intervalo de valores de $L$ a partir del numerador. Tomé la unión de los intervalos completos antes de buscar otros valores de $h_j$ para los huecos.

Para la cota de $B_i$, suponé $B_i\le b<v-1$ con $b\ge0$. Seleccioná la mayor y $b$ secundarias que incluyan todas las de tamaño $>i$. Escribí $P(x)=x(x-1)$. Los grados $x$ de los puntos en la selección cumplen $\sum P(x)\le b(b+1)$. Para cada entero $a\ge1$ vale $P(x)\ge2ax-a(a+1)$. Así las incidencias de las secundarias elegidas no superan
$$
 E=\min\left(bK,\left\lfloor\frac{b(b+1)+va(a+1)}{2a}\right\rfloor-K\right).
$$
Usé el menor $a\ge1$ con $va(a+1)\ge b(b+1)$. Las $L-b-1$ restantes deben aportar al menos $Kq-E+b$ en tamaños menos uno y al menos $P(v)-P(K)-E(K-1)$ en pares ordenados. Por tanto ya se certifica $B_i>b$ si
$$
 L\le b+\max\left(\left\lceil\frac{Kq-E+b}{i-1}\right\rceil,
 \left\lceil\frac{P(v)-P(K)-E(K-1)}{P(i)}\right\rceil\right).
$$
El extremo está incluido. El mínimo de los techos da el extremo superior del intervalo de cada patrón. El inferior sale de la diferencia entre el área y la demanda tras descontar los aportes de los pisos. Usar $K-2$ en lugar de $J$ exige mayor margen y solo debilita las cotas de incidencia.

El primer recorrido cubrió 802.050.067 ternas $(v,K,L)$ repartidas en 289.034 pares $(v,K)$. Son datos numéricos que pasan las cotas, no una enumeración de espacios realizables. Un segundo recorrido conservó la partición del borrador y reprodujo su tabla.

| Pisos | Ternas en intervalos completos propios | Ternas adicionales | Intervalos del borrador | Individuales del borrador |
|---|---:|---:|---:|---:|
| 1 | 35.169.667 | 0 | 289.034 | 0 |
| 2 | 120.315.086 | 0 | 235.837 | 0 |
| 3 | 239.748.742 | 1.227 | 171.246 | 10.618 |
| 4 | 406.815.308 | 37 | 93.897 | 518 |

Ambos recorridos terminaron sin huecos. Revisé además el verificador original. Bajar $h_j$ no afecta las exigencias de los otros pisos. El mayor valor permitido en cada uno maximiza el margen conjunto. El recorrido de los intervalos decrecientes no salta el extremo inferior.

## 4. Corolario y diez puntos

Leí [CONO, §4.3](CONO.md) y [MEZCLA, §1](MEZCLA.md). En el corolario se disuelven tantas ternas como omisiones distintas. La esquina común se cuenta una sola vez. Una de las ternas disueltas tiene a lo sumo un punto en cada una de las dos mayores sobrevivientes. Así queda algún punto fuera de su unión. Por tanto $K+J\le v-2$. Al quitar las unidades, fuera del eje común valen las dos opciones consecutivas de cada cara. En el eje, perder los tres sucesores exigiría omitir la esquina y las dos vecinas. La cara que pidió omitir la esquina violaría (i). Las disjunciones y (iii) aseguran las presencias requeridas.

En diez puntos reconstruí la incidencia y comprobé los pares en el plano, en la restricción y en la extensión. Las filas locales piden 17 rebajas $w$. La geometría admite a lo sumo nueve. Por tanto el ejemplo refuta la extensión abstracta de C2 y no refuta una afirmación limitada a filas con conteo conjunto realizable.

Calculé $h=(1,3,6,10,15,21,24,18)$ contando directamente los subconjuntos cuyo complemento genera. Con una sola omisión y todas las otras unidades presentes queda $(1,3,6,10,11,4)$. Construí la matriz de divisibilidad entre grados cuatro y cinco. De 5.985 cuartetos, 78 alcanzan el máximo de diez divisores. La prueba manual también vale. Tres monomios positivos con sombras disjuntas se reducen a tres cuadrados de soportes disjuntos tras restar $(1,1,1)$. Un cuarto positivo comparte dos divisores. Uno de borde con dos coordenadas positivas comparte al menos uno y ya perdió otro por la coordenada nula.

Enumeré las uniones de omisiones distintas permitidas por (i) y (ii). Con dos a seis omisiones aparecen 93, 308, 587, 644 y 382 uniones. Para cada una armé el ideal completo de C2_DIEZ, §3. Los 2.014 ideales pasaron cierre, pureza, patrón y serie. Con una omisión quedan al menos once candidatas fuera de la esquina para una segunda omisión, aun excluyendo las dos vecinas si se pidió omitir la esquina. Nueve presencias no las bloquean todas.

## 5. Extensión en el borde de dos rectas

**Propuesta de esta revisión.** Supongamos que hay dos rectas largas y $K+J=v-1$. Las dos mayores se cortan y cubren todos los puntos. Cualquier otra recta mide dos. Sea $N=v-2$, $D=N-3$, $a=N-K$ y $b=N-(J+2)=K-3$. Entonces $a+b=D$.

Si $K\le v-3$ y $K\ge5$, tomamos el símplice de grado a lo sumo $D$ con $x<a$ e $y<b$. Las dos regiones descontadas se cruzan solo en $(a,b,0)$ de grado $D$. Para obtener la serie con las dos restas completas, quitamos $(0,0,D)$. Su único divisor inmediato conserva el sucesor en $y$ porque $b\ge2$. Los demás puntos inferiores conservan el sucesor en $z$. El interior es puro y tiene la serie exacta. Vale $K\ge5$ automáticamente en este borde para $v\ge200$.

Si $K=v-2$ y hay otra recta larga, esta mide tres y la serie residual tiene coeficiente $-1$ en grado $D$. Si $K=v-1$, las dos caras ya exceden $h_1$. Junto con DOS_CARAS_GRANDES, esto caracteriza la existencia de las dos caras para $v\ge200$. Basta y es necesario que $K\le v-3$ o que $K=v-2$ y sea la única recta larga.

Como control adicional, para $5\le K\le25$ y $2\le q=v-K\le K-1$ armé 252 ideales completos y comprobé las 21 obstrucciones con $q=2$. El conteo de referencia usó los independientes del dual.

## 6. Reproducción

Desde [la carpeta de controles](revision_dos_caras/), con los cuatro registros en esa carpeta.

```
c++ -std=c++17 -O2 intervalos.cpp -o intervalos
./intervalos
./intervalos tabla
python3 diez.py
python3 borde.py
```

Los controles tienen topes propios y exigen comprobaciones activas. Los programas y esta revisión se escribieron sin modificar los originales.
