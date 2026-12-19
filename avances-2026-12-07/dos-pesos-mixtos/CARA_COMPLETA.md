# La conjetura F′ para todo tamaño

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Teorema de la cara completa, asistido por cómputo.** Sea $P$ un espacio lineal simple de rango tres con $v$ puntos.
Existe un ideal de orden puro de grado $v-3$ con serie $h(P^*)$ que contiene
$$
 F=\{(x,y,0):x+y\le v-3\}.
$$
En particular vale F′ de [BANDAS, §3](BANDAS.md) para todo $P$ que no sea un casi lápiz.
En el casi lápiz el ideal es $F$ y el resto es vacío.

**Alcance.** F′ es una afirmación auxiliar sobre un color de peso unitario.
La conjetura de Stanley en corrango tres con pesos arbitrarios sigue abierta.

**Revisión.** [Otra instancia de Codex](REVISION_CARA_COMPLETA.md) reconstruyó los 482 ideales completos y verificó de forma independiente el tramo de 18 a 1023.
Su control en C++ usó otra partición. Cubrió 36.020.477 cuádruplas de parámetros.
Son cotas sobre los datos, no un recuento de espacios realizables.

## 1. Reducciones a mano

Seguimos [CARA_RESERVADA](CARA_RESERVADA.md) y [PISOS_CARA](PISOS_CARA.md).
La primera nota cubre los casos con a lo sumo una recta de tamaño al menos tres.
Cubre también el caso con dos o más si
$$
 L-v\ge \lfloor(v-1-K)/2\rfloor+\binom{J+1}2. \tag{C}
$$
Aquí $L$ cuenta todas las rectas. Las dos mayores miden $K$ y $J+2$ en ese orden.
Fijamos una mayor, $L_0$. Las demás son secundarias.

La segunda nota cubre $v\ge1024$.
Queda el caso con dos o más rectas de tamaño al menos tres en que falla (C) y $v\le1023$.
La §1 de PISOS_CARA hasta la desigualdad $K^2<6v$ no exige $v\ge1024$.
En particular
$$
 v\le L,\quad K\le\lfloor(v+1)/2\rfloor,\quad K^2<6v,\quad 1\le J\le K-2.
$$

## 2. Un certificado para un intervalo de cantidades de rectas

Sean $18\le v\le1023$ y $l\le L\le U$.
Queremos un certificado que sirva para todos los espacios con esos datos y $K,J$ fijos.
Reservamos $F$. El ideal residual pedido tiene parámetro $v-1$ y grado $v-4$.
Usamos uno o dos pisos gruesos, de espesores $(2)$, $(2,3)$ o $(2,4)$, y luego pisos finos.

**Elección.** El dato de cada piso grueso es su espesor $r$ y un entero $h$.
La suma $W$ empieza en $v-1$ y baja en $r$ antes de formar ese piso.
Ponemos $h$ doses y $W-2h$ unos, en ese orden.
Se exige $0\le2h\le W$ y $W-h\ge2$.
Al tener partes de tamaño a lo sumo dos, el piso admite encima toda composición de suma correcta.
Para todo corte nuevo $a$ con $1\le a\le W-2$ hay un corte viejo en $\{a,a+1\}$.

Sea $B_i$ la cantidad de secundarias de tamaño $>i$.
Para cada $i\ge2$ sumamos en $D_i$ los aportes de los pisos gruesos.
La fórmula (3) de PISOS_CARA da los siguientes aportes por piso.

| índice | $2\le i<r$ | $i=r$ | $i=r+1$ | $i>r+1$ |
|---|---:|---:|---:|---:|
| aporte | 1 | $W-h$ | $h$ | 0 |

Los pisos finos deben dar $t_i=B_i-D_i$ partes de tamaño $i$.
El margen ganado en cada piso grueso es $h-1$, por la misma resta de área y demanda de PISOS_CARA, §3.
La cuenta vale con cualquier número de unos.

**Condiciones suficientes.** Sea $r_*$ el último espesor grueso y $k=v-1-K-\sum r$.
Pedimos
$$
 k\ge J,\qquad l-v+\sum(h-1)\ge\lfloor k/2\rfloor+\binom{J+1}2. \tag{M}
$$
Para $2\le i\le r_*+1$ pedimos
$$
 B_i\ge D_i+\begin{cases}
 \max(1,\lfloor(k+i-1)/(i+1)\rfloor)& i\le J,\\
 0&i>J.
 \end{cases} \tag{T}
$$

**Por qué bastan.** La demanda $R_i=\sum_{c>i}t_c$ es no negativa y se anula para $i>J$.
Usamos $J$ niveles, aun si los últimos tienen demanda cero.
Por (M) hay filas suficientes, incluido $J=k$ por la prueba de CARA_RESERVADA, §2.
Como en PISOS_CARA, §3, si el nivel $i\ge2$ sigue activo con resto positivo, la diferencia con el nivel anterior es $t_i-c$.
Aquí $c$ cuenta sus pagos anteriores menores que $k$.

- Para $i\le r_*+1$, si $c=0$ basta $t_i\ge1$.
  En la primera ronda contada hay $p$ niveles activos y la oferta $u_i=f_p+p-i$ es menor que $k$.
  Los largos desde $f_p$ son distintos porque $f_p<k$.
  Quedan a lo sumo $p+f_p\le k+i-1$ filas.
  Cada una de esas $c$ rondas retiró al menos $i+1$ filas.
  Para la ronda actual aún hay al menos $i+1$.
  Así $(c+1)(i+1)\le k+i-1$ y (T) implica $t_i>c$.
- Para $i\ge r_*+2$ se conservan $t_i=B_i$ y las demandas originales desde $i$.
  Si $B=B_{i+1}=1$, la única secundaria que contribuye da $R_i\le J\le k$.
  Si $B\ge2$, la desigualdad (1) del informe de [D′](../../continuacion-2026-11-27/informe.md) da
  $R_i-k\le1+\sum r+\binom B2-iB\le\binom B2$.
  En efecto, $1+\sum r$ es 3, 6 o 7, respectivamente, y $i$ es al menos 4, 5 o 6.
  En los dos casos vale $c<B\le t_i$ como en PISOS_CARA.
  El caso $B=0$ excluye la demanda positiva.

La Proposición 4 de D′ y sus pisos finos completan el certificado.
Por el balance, la serie es la residual.
Agregar la cara da el ideal pedido.

## 3. Cómo controlar (T) sin enumerar espacios

Para $a$ lugares y suma al menos $X$, sea $m(X,a)$ el mínimo de $\sum_j x_j(x_j-1)$ con $x_j$ enteros no negativos.
Si $\max(X,0)=pa+b$ y $0\le b<a$, entonces
$$m(X,a)=ap(p-1)+2pb.$$
Pasar una unidad del mayor al menor cuando difieren en dos o más disminuye estrictamente la suma.
Se alcanza el mínimo equilibrando.

**Intervalos imposibles.** Escribimos $q=v-K$.
Siempre $U\ge v$ y $U\ge2+(K-1)(J+1)$ por las dos rectas mayores.
Para cada secundaria $A$ escribimos $x_A=|A|-1$.
Las que tocan $L_0$ aportan en total $Kq$ a la suma de los $x_A$.
Cada secundaria tiene al menos $x_A$ puntos exteriores.
Por disjunción de pares exteriores, $\sum x_A(x_A-1)\le q(q-1)$.
Fijando una secundaria con $x_A=J+1$ y completando con ceros, deben cumplirse
$$
 Kq\le(U-1)(J+1),\qquad
 J(J+1)+m(Kq-J-1,U-2)\le q(q-1).
$$
Contar todos los pares ordenados pide además
$$v(v-1)\le K(K-1)+(U-1)(J+2)(J+1).$$
La función `posible` descarta solo violaciones de estas condiciones.

**Contradicción con pocos tamaños grandes.** Para probar $B_i\ge b+1$ suponemos $B_i\le b$.
Si $b<0$ es imposible. Si $b\ge v-1$ el control no concluye.
En otro caso elegimos $b$ secundarias que incluyan todas las de tamaño $>i$.
Hay suficientes pues $L\ge v$.
Quedan a lo sumo $s=U-1-b$ sin elegir, de tamaño $\le i$.
Sea $I$ la cantidad de incidencias de las elegidas junto con $L_0$.
Tiene cota superior $K+b(J+2)$ y cota inferior
$$
 I_0=K+\max\left\{Kq-s(i-1)+b,\
 \left\lceil\frac{v(v-1)-K(K-1)-si(i-1)}{J+1}\right\rceil\right\}.
$$
La primera cota inferior usa la suma de $x_A$.
La segunda reparte los pares ordenados que faltan.
Cada incidencia elegida fuera de la cuenta de $L_0$ aporta a lo sumo $J+1$ de esos pares.
Sean $d_p$ los grados de los puntos en las $b+1$ rectas.
Como dos rectas se cortan a lo sumo una vez,
$$
 m(I_0,v)\le\sum_p d_p(d_p-1)\le b(b+1).
$$
La función `admite` devuelve falso solo si la suposición es imposible.
Cada vez que se usa (T), `basta` exige esa respuesta para el valor pedido menos uno.

## 4. Partición y comprobación finita

**De 18 a 1023.** [Programa](segmentos/umbral_cara.py) y [registro](segmentos/umbral_cara.log).
Para cada $v,K,J$ del rango de la §1 se toma
$$U=v+\lfloor(v-1-K)/2\rfloor+\binom{J+1}2-1.$$
La falla de (C) garantiza $L\in[v,U]$.
Se separa ese intervalo después de $U-\lfloor(v-3)/2\rfloor$.
Esto solo acelera la prueba.
Si ningún certificado inicial sirve al intervalo y no se lo descartó, se comprueba por separado cada entero del intervalo.
El verificador termina con estos conteos de intervalos aceptados, sin contar los imposibles que descartó.

| espesores | intervalos |
|---|---:|
| $(2)$ | 147.325 |
| $(2,3)$ | 39 |
| $(2,4)$ | 1.950.133 |
| sin cubrir | 0 |

**Hasta 17.** La [revisión de BANDAS, §3.3](REVISION_BANDAS.md) ya comprobó los perfiles hasta 17.
Para independizar el control del buscador se guardan [482 testigos](segmentos/caras_17.txt) con su [verificador](segmentos/verifica_caras_17.py) y [registro](segmentos/verifica_caras_17.log).
Solo hacen falta perfiles con al menos dos rectas de tamaño $\ge3$ que fallen (C).
La enumeración usa los tamaños en orden no creciente.
Su suma de pares no puede superar $\binom v2$.
Si la mayor mide $K$, cada secundaria de tamaño $s$ usa al menos $\binom{s-1}2$ pares de los $v-K$ puntos exteriores y $s+K\le v+1$.
Los pares sobrantes son rectas de tamaño dos.
Estas condiciones necesarias pueden admitir perfiles no realizables.

Cada máscara hexadecimal selecciona maximales de grado $v-4$ en orden lexicográfico desde el bit menos significativo.
El cierre por divisores da un ideal puro por construcción.
Se compara en cada grado con $h'$ de BANDAS, §3.
El programa exige exactamente una máscara por perfil.
No necesita el optimizador que encontró las máscaras.

**Reproducción.** Desde esta carpeta, con Python sin optimización, ejecutá

```
python3 segmentos/verifica_caras_17.py
python3 segmentos/umbral_cara.py
```

Ambos controles usan enteros y solo la biblioteca estándar.
Con ellos y las dos notas de la §1 queda probado el teorema con asistencia de cómputo. $\square$
