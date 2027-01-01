# El Teorema 7 en todo corrango

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Alcance

**Resultado candidato a mano.** Sea $M$ una matroide de rango $r\ge1$ y corrango $c\ge3$.
Supongamos que todo circuito tiene tamaño al menos $r-1$.
Supongamos que todo cocircuito tiene tamaño al menos $c$.
Entonces $h(M)$ es una O-sucesión pura.

Usamos el [Teorema 7 y el Lema 8 de la sección 10](../../RESULTADO.md).
Extendemos el Lema 9 a todos los parámetros, sin enumeración por computadora.
El [anexo, §2.10](../../ANEXO_CONTINUACION.md) dejaba pendientes $c\ge13$ y $r+c<2c^3$.
En corrango tres, las hipótesis exigen dual simple con rectas de hasta cuatro puntos.
Sigue abierto el caso de pesos arbitrarios.

## 2. Las dos condiciones

Escribamos $N=M^*$ y $n=r+c$.
En $N$, todo conjunto de $c-1$ elementos es independiente.
Cada hiperplano tiene tamaño a lo sumo $c+1$.
Sean $\rho$ y $\lambda$ las cantidades de hiperplanos de tamaños $c+1$ y $c$, respectivamente.

Pongamos
$$
 P=\binom{n-2}{r-1},\quad Q=\binom{n-1}{r},\quad
 A=\binom{n}{c-1},\quad L=\lambda+(c-1)\rho.
$$
Son $P,Q$ las cantidades de monomios de grados $r-1,r$ en $c$ variables.
Numeremos las variables de $0$ a $c-1$.
El color de un monomio de exponentes $e_i$ es $\sum_i i e_i$ módulo $q=c+1$.
Escribamos $K_t(d)$ para la cantidad de monomios de grado $d$ y color $t$.

El Lema 8 da las cotas
$$
 \binom{c+1}{2}\rho+c\lambda\le A,\qquad
 r\lambda+\rho\le\binom{n}{r-1},\qquad
 \binom{r-1}{2}\rho\le\binom{n}{r-3}\quad(r\ge3).
 \tag{1}
$$
Con $r\le3$ vale $\rho\le1$, lo cual incluye la tercera cota para $r=3$.
Con $r=1$ vale $\rho=0$.

Elijamos $t$ que maximice $K_t(r-1)$.
El Teorema 7 pide
$$
 \rho\le K_t(r-1),\qquad L+K_t(r)+K_{t-1}(r)\le Q.
 \tag{2}
$$
En su construcción se quitan $\rho$ monomios del color $t$ en grado $r-1$.
Se quitan también sus múltiplos de grado $r$.
Fuera de esos múltiplos se quitan $\lambda$ monomios adicionales de grado $r$.
Estos últimos evitan los colores $t,t-1$.

## 3. La primera condición

Por promedio, $K_t(r-1)\ge\lceil P/q\rceil$.
Esto basta si $r\le2$.
Sea $r\ge3$.
La primera y la tercera cota de (1) dan
$$
 \frac{q\rho}{P}\le
 \frac{2n(n-1)}{c\max\{r(r+1),(c+2)(c+3)\}}.
 \tag{3}
$$
Hasta $r=c+2$ el lado derecho crece con $r$.
Desde allí decrece, pues $n/r$ y $(n-1)/(r+1)$ decrecen.

Para $c\ge5$, el máximo es
$$
 \frac{4(c+1)(2c+1)}{c(c+2)(c+3)}\le1.
$$
La diferencia entre denominador y numerador es $c^2(c-3)-6c-4$.
Es positiva para $c\ge5$.

Para $c=3$, (3) basta en $r=4$ y $r=9$, y por monotonía hacia afuera.
Para $c=4$, basta en $r=5$ y $r=7$, y por monotonía hacia afuera.
Completamos las cinco excepciones usando la primera cota de (1).

| $c$ | $r$ | $P$ | $\lceil P/q\rceil$ | $\lfloor A/\binom{c+1}{2}\rfloor$ |
|---|---|---|---|---|
| 3 | 5 | 15 | 4 | 4 |
| 3 | 6 | 21 | 6 | 6 |
| 3 | 7 | 28 | 7 | 7 |
| 3 | 8 | 36 | 9 | 9 |
| 4 | 6 | 56 | 12 | 12 |

## 4. La cantidad de monomios que hay que quitar

Mostremos $L\le Q/2$ para $r\ge2$.
Para $r=2$, la segunda cota de (1) y $\rho\le1$ dan
$$
 L\le(c+2)/2+(c-3/2)\rho\le (3c-1)/2.
$$
Esto basta para $c\ge5$ porque $Q=c(c+1)/2$.
Para $c=4$ da $L\le5$ por integridad.
Para $c=3$, la primera cota de (1) da $3L\le10$, luego $L\le3$.

Para $r\ge3$, la primera cota de (1) da
$$
 L\le A/c+(c-3)\rho/2.
$$
Si $r\ge c+2$, sustituyamos $\rho\le 2A/(c(c+1))$.
Resulta
$$
 \frac LQ\le \frac{2(c-1)n}{c(c+1)(r+1)}
 \le\frac{4(c-1)}{c(c+3)}\le\frac12.
$$
La última desigualdad equivale a $c^2-5c+8\ge0$.

Si $3\le r\le c+2$, usemos la tercera cota de (1).
Resulta
$$
 \frac LQ\le f(r)=\frac{r+c}{c(r+1)}
 +\frac{(c-3)r(r+c)}{c(c+1)(c+2)(c+3)}.
$$
La función es convexa porque $(r+c)/(r+1)=1+(c-1)/(r+1)$ y $c\ge3$.
Basta mirar los extremos.
En $c+2$ vuelve a dar $4(c-1)/(c(c+3))$.
En el otro extremo,
$$
 \frac12-f(3)=\frac{c-3}{c}
 \left(\frac14-\frac{3}{(c+1)(c+2)}\right)\ge0.
$$

## 5. Dos colores consecutivos

Sea $r\ge2$.
Probaremos para todo $s$ que
$$
 K_s(r)+K_{s-1}(r)\le\lceil Q/2\rceil.
 \tag{4}
$$

### Cota por vecinos

Para cada monomio $u$ de grado $r$ y color $s$, contemos sus variables presentes.
Sea $b$ esa cantidad.
Por cada variable presente $x_i$ y cada $j\ne i$, enviemos $1/b$ a $ux_j/x_i$.
El monomio $u$ envía $c-1$ en total.
Cada receptor tiene color distinto de $s$.

Sea $v$ un receptor con $h$ variables presentes.
Para cada $x_j$ presente en $v$ hay a lo sumo un posible $i$.
En efecto, el color de $vx_i/x_j$ debe ser $s$.
Los índices permitidos son distintos módulo $q$.
Cada emisor tiene al menos $\max(1,h-1)$ variables presentes.
Así, $v$ recibe a lo sumo $h/\max(1,h-1)\le2$.

Se sigue que
$$
 (c-1)K_s(r)\le2(Q-K_s(r)),\qquad K_s(r)\le 2Q/q.
$$
Sumemos las cotas para $s$ y $s-1$.
Para $c\ge7$, obtenemos (4).

### Los cuatro módulos chicos

Para $4\le q\le7$ usamos el filtro de raíces de la unidad.
Tomemos una raíz $\omega$ de orden $d>1$ divisor de $q$.
Definamos
$$
 B_r(\omega)=[z^r]\prod_{j=0}^{c-1}(1-z\omega^j)^{-1}
 =[z^r]\frac{1-z\omega^{-1}}{(1-z^d)^{q/d}}.
$$
El producto completo de $q$ factores incorpora el índice faltante $q-1$.
Al sumar las potencias de cada raíz obtenemos
$$
 q(K_s(r)+K_{s-1}(r))
 =2Q+\sum_{\substack{\omega^q=1\\\omega\ne1}}
 \omega^{-s}(1+\omega)B_r(\omega).
 \tag{5}
$$
En efecto, cada monomio aporta $q$ si tiene uno de los colores pedidos.
En otro caso aporta cero.
La raíz $-1$ no contribuye a la suma.

- **$q=4$.** Solo quedan $i$ y $-i$.
  Cada $B_r$ es cero o una potencia de $i$.
  Los dos sumandos son conjugados, con parte real a lo sumo uno.
  La suma de los dos conteos es a lo sumo $Q/2+1/2$.
  Por integridad vale (4).
- **$q=5$ o $q=7$.** Cada raíz restante tiene orden $q$.
  Para $r=2$ todos los $B_r$ son cero.
  Para $r\ge3$ se cumple $|B_r|\le1$ y $Q\ge20$.
  Así el lado derecho de (5) vale a lo sumo $2Q+2(q-1)\le qQ/2$.
- **$q=6$.** Quedan dos raíces de orden tres y dos de orden seis.
  Para $r=2$ todos sus $B_r$ son cero.
  Para $r\ge3$ las primeras cumplen $|B_r|\le1+r/3$.
  Las segundas cumplen $|B_r|\le1$.
  El lado derecho de (5) vale a lo sumo $2Q+8+4r/3\le3Q$.
  En efecto, $Q=\binom{r+4}{4}$ vale $35$ en $r=3$.
  Desde allí crece al menos dos por paso.

## 6. Conclusión y controles

Para $r\ge2$, la integridad da $L\le\lfloor Q/2\rfloor$.
Al sumar (4) obtenemos la segunda condición de (2).
Para $r=1$ tenemos $L=\lambda\le1$, $Q=c$ y cada color aparece a lo sumo una vez.
Sirve cualquier $t$ que maximice $K_t(r-1)$. Así se cumplen ambas condiciones de (2). $\square$

**Intento insuficiente.** Aplicar la cota por vecinos dos veces da $4Q/(c+1)$.
Para $c\le6$ esa cantidad supera $Q/2$.
Por eso se usó (5) en esos casos.

**Control finito.** [Programa](control_vecinos.py) y [registro](vecinos.log).
El programa cuenta por recurrencia los colores de todos los grados hasta 64.
Recorre los corrangos de 3 a 64.
El control cubre los pares enteros no negativos $(\rho,\lambda)$ admitidos por (1).
Incluye las cotas de $\rho$ para $r\le3$.
Para cada $(c,r)$ toma el mayor $\rho$ admisible y luego el mayor $\lambda$ compatible.
Esto maximiza también $L$.
En efecto, las dos cotas enteras de $L$ son
$$
 \left\lfloor A/c+(c-3)\rho/2\right\rfloor,\qquad
 \left\lfloor\binom{n}{r-1}/r+(c-1-1/r)\rho\right\rfloor.
$$
Ambas son no decrecientes en $\rho$.
El programa verifica (2) para ese par extremo.
Comprueba también la cota por vecinos y (4) para $r\ge2$.
Este control no interviene en la prueba.

La [revisión independiente por IA](REVISION_COTA_POR_VECINOS.md) tuvo dos vueltas.
Se precisaron el residuo elegido y la maximización del control.
