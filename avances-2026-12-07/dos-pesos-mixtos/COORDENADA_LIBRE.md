# Coordenada libre y unicidad de la masa total

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

Sea $N$ una geometría de rango tres con seis puntos.
Al punto $p$ asígnele $a_p$ copias paralelas, con $a_p$ entero positivo.
Escriba $n=\sum_p a_p$.
Llame representable a toda suma de pesos, permitiendo repeticiones.
Hay **unicidad** si la única representación de $n$ usa cada punto una vez.
Es la condición de [Secciones puras](SECCIONES_PURAS.md), §1.

Un certificado es un ideal de orden puro con la serie $h$ del dual.
Cada sitio indica los exponentes de un maximal aumentados en uno.
Sus tres entradas son positivas y suman $n$.

**Resultado candidato a mano.**
Hay unicidad y existen certificados con entradas no representables.
Esto ocurre incluso para la perturbación de [Descenso cíclico](DESCENSO_CICLICO.md), §4.
Construimos un intervalo entero de certificados para la misma geometría ponderada.

- En cada certificado del intervalo queda alguna entrada no representable, si hay unicidad.
  Por tanto queda algún ciclo estricto, incluso en cada extremo.
- Para pesos perturbados, tomar partes enteras puede fallar dentro del intervalo.
  En ambos extremos siempre funciona.

El segundo punto solo vale para la familia aquí construida.
El primero trata de certificados concretos.
Queda abierta la existencia de otros certificados sin ciclos en general.

## 2. Siete sitios

Numere los puntos desde cero.
Tome las ternas $045,135,234$ y complete las demás parejas con rectas ordinarias.
Las ternas no comparten parejas.
Ponga $v_i=a_i$ y $w_i=a_{3+i}$ para $0\le i\le2$.
Use índices módulo tres en $v,w$ y en las coordenadas.
En lo sucesivo $j=i+1$ y $k=i+2$.
Defina
$$
 T_i=v_i+w_j+w_k,\qquad
 u_i=v_j,\qquad z_i=v_j+w_i,\qquad A_i=n-T_i=z_i+v_k.
$$
Las masas de las rectas ordinarias son $v_i+w_i$ y $v_i+v_j$.

Tome un entero $c$.
Use el sitio central $C=(z_0,z_1,z_2)$.
Agregue los siguientes seis sitios, escritos en el orden de coordenadas $(i,j,k)$.
$$
 \begin{aligned}
 Q_i&=(A_i,x_{ij},x_{ik})=(A_i,c-z_i,n-c-v_k),\\
 P_i&=(u_i,y_{ij},y_{ik})=(v_j,n-c-v_j+w_j,c-w_j).
 \end{aligned}                                                        \tag{1}
$$
Cada sitio suma $n$.
Trabajaremos con las desigualdades cerradas
$$
 u_l\le x_{il}\le z_l\le y_{il}\le A_l\qquad (i\ne l).                   \tag{2}
$$
Garantizan entradas positivas.
En la coordenada $i$, $Q_i$ alcanza el máximo y $P_i$ el mínimo.
Se permiten empates.

Al sustituir (1), la condición (2) equivale a $L\le c\le U$, donde
$$
 \begin{aligned}
 L &=\max_i\{A_i,z_i+w_j,z_i+w_k,w_0+w_1+w_2\},\\
 U &=\min_i\{z_i+z_j,n-v_i-v_k,A_k+w_j\}.
 \end{aligned}                                                        \tag{3}
$$
En efecto, las dos cotas de $x_{ij}$ dan $A_i\le c\le z_i+z_j$.
Las de $x_{ik}$ dan $z_i+w_j\le c\le n-v_i-v_k$.
Las de $y_{ij}$ dan $\sum_l w_l\le c\le n-v_j-v_k$.
Las de $y_{ik}$ dan $z_k+w_j\le c\le A_k+w_j$.
Recorra los tres índices para obtener (3).
Cada candidato a $L$ suma tres puntos distintos.
Cada candidato a $U$ suma cuatro puntos distintos.

## 3. Numerador a mano

Probamos que todo entero del intervalo da un certificado.
Sea $B(p)$ el conjunto de ternas enteras $b$ con $0\le b_l<p_l$ para cada $l$.
Sea $I$ la unión de las siete cajas.
Considere el polinomio
$$
 G(X)=1-\prod_{l=0}^2(1-X_l)\sum_{b\in I}X^b .
$$
Anote la masa $n-|b|$ de cada término $X^b$.
Escriba $E(m)=t^{n-m}$ al reunir los términos por masa.

Por el [numerador de rectas](DESCENSO_CICLICO.md), §3, se busca
$$
 7E(0)+\sum_i\big(
 E(T_i)+E(v_i+w_i)+E(v_i+v_j)-3E(v_i)-2E(w_i)\big).                    \tag{4}
$$
En efecto, cada punto de peso $v_i$ pertenece a cuatro rectas.
Cada punto de peso $w_i$ pertenece a tres.
Evaluar en uno determina el coeficiente de $E(0)$.
El numerador de una caja individual usa
$F(p)=\prod_l(1-X_l^{p_l})$.

**Descomposición.**
Empiece por $C$ y los tres $Q_i$.
La intersección de dos cajas $B(Q_i)$ distintas está dentro de $B(C)$ por (2).
La intersección con $B(C)$ sustituye $A_i$ por $z_i$ en $Q_i$.
Llame $Q'_i$ al sitio así recortado.

Ahora agregue los $P_i$.
La intersección de $B(P_i)$ con $B(P_j)$ está dentro de $B(Q_k)$.
Además $B(P_i)\cap B(Q_i)$ está dentro de $B(C)$.
Dentro de $B(P_i)$, las otras dos cajas $B(Q_j),B(Q_k)$ cubren dos franjas.
Tras retirarlas queda, sobre $[0,u_i)$, el rectángulo
$$
 [x_{kj},y_{ij})\times[x_{jk},y_{ik})
$$
en coordenadas $j,k$.
El centro cubre allí $[x_{kj},z_j)\times[x_{jk},z_k)$.
Por tanto
$$
 \begin{aligned}
 G&=1-F(C)-\sum_i(F(Q_i)-F(Q'_i))-\sum_i(1-X_i^{u_i})D_i,\\
 D_i&=(X_j^{x_{kj}}-X_j^{y_{ij}})(X_k^{x_{jk}}-X_k^{y_{ik}})
 -(X_j^{x_{kj}}-X_j^{z_j})(X_k^{x_{jk}}-X_k^{z_k}).
 \end{aligned}                                                        \tag{5}
$$
La identidad admite rectángulos vacíos.

**Ejes y planos.**
Los términos axiales dan $\sum_i E(T_i)$.
Para los términos con exactamente dos coordenadas positivas anule $X_i$.
Las esquinas máximas de la proyección se leen de
$$
 (A_j,x_{jk}),\quad (y_{ij},y_{ik}),\quad(x_{kj},A_k).
$$
Las otras proyecciones quedan cubiertas por (2).
Permita esquinas redundantes en esta lista.
La expansión de (5) da en este plano
$$
 -E(x_{ji})-E(u_i)-E(x_{ki})
 +E(u_i+d_{ij})+E(u_i+d_{ik}),
$$
donde
$$
 d_{ij}=y_{ij}-x_{kj}=w_j,\qquad d_{ik}=y_{ik}-x_{jk}=v_k.
$$
Las dos masas positivas con signo más corresponden a las rectas ordinarias.

**Tres coordenadas positivas.**
El centro y los $Q_i$ aportan $4E(0)-\sum_i E(A_i-z_i)$ en (5).
Cada $X_i^{u_i}D_i$ aporta
$$
 E(0)-E(d_{ij})-E(d_{ik})-E(z_i-u_i)
 +E(n-u_i-x_{kj}-z_k)+E(n-u_i-z_j-x_{jk}).
$$
Las dos últimas masas valen $c-z_k=x_{ki}$ y $n-c-v_j=x_{kj}$.
Al recorrer $i$, cancelan exactamente los seis términos planos con masas $x_{il}$.
Los términos restantes dan (4), pues $A_i-z_i=v_k$ y $z_i-u_i=w_i$.

Esto verifica toda la serie.
El término de grado $n$ cuenta siete sitios distintos.
En efecto, la intersección de cajas de sitios distintos tiene suma de lados menor.
Todos los maximales tienen grado $n-3$. $\square$

## 4. Unicidad con ciclos

Suponga que hay unicidad.
Cada suma de un subconjunto tiene entonces una sola representación.
Basta agregar el complemento.

Suponga representables los seis $x_{il}$.
La identidad
$$
 x_{ij}+x_{ji}=n-v_i-z_i
$$
obliga a excluir el punto de peso $v_i$ de la representación de $x_{ij}$.
También obliga a excluir el punto de peso $v_j$, pues $z_i=v_j+w_i$.
En particular, la representación de $x_{ik}$ excluye el punto de peso $v_i$.
Pero $x_{ij}+x_{ik}=T_i$ exige ese punto.
Esto es imposible.
Por [Descenso cíclico](DESCENSO_CICLICO.md), §3, queda al menos un ciclo estricto.
El argumento incluye ambos extremos de (3).

**Familia explícita.**
Tome $a_p=K-2^p$ con $K\ge256$ entero.
Así $n=6K-63$.
Toda representación de $n$ usa seis sumandos, pues
$$
 5(K-1)<6K-63<7(K-32).
$$
Sus seis potencias de dos suman $63$.
La escritura binaria tiene seis unos.
Combinar dos potencias iguales reduciría el número de sumandos.
Así aparece cada potencia una sola vez y hay unicidad.
La sustitución en (3) da
$$
 L=3K-14,\qquad U=4K-60.
$$
Para $K=256$ y $c=886$ los sitios, en orden $0,1,2$, son
$$
 \begin{array}{ccc}
 (754,384,335)&(332,747,394)&(407,333,733)\\
 (254,573,646)&(662,252,559)&(580,638,255)\\
 &(502,492,479)&
 \end{array}
$$
Aquí $n=1473$.
La entrada $384$ está entre el mayor peso y el doble del menor.

## 5. Descenso en los extremos

Tome seis pesos originales $a_p$ de suma $n_0$.
Aplique la perturbación de [Descenso cíclico](DESCENSO_CICLICO.md), §4.
$$
 D=8n_0\cdot64,\qquad a'_p=Da_p+64-2^p.
$$
En este apartado $n=\sum_p a'_p$ es la masa total nueva.
Suponga que el intervalo (3) para los pesos nuevos es no vacío.
Divida por $D$ cada coordenada de los siete sitios y tome la parte entera.

**El interior puede fallar.**
Para pesos originales unitarios se tiene $K=D+64=3136$ en el §4.
Elija $c=7K/2-10$.
El sitio $Q_0$ es $(3K-14,3K/2,3K/2-49)$.
Al dividir y tomar pisos da $(3,1,1)$.
Su suma debería ser seis.

**Ambos extremos funcionan.**
Elija $c$ igual a cualquiera de los extremos para los pesos nuevos.
Por (3), $c$ suma tres o cuatro puntos distintos.
Su complemento $n-c$ suma tres o dos.
La parte entera tras dividir por $D$ recupera la suma original de cada subconjunto.
En particular recupera un extremo del intervalo original.
Esto se debe a que la operación conmuta con máximos y mínimos.
Por la misma razón, el intervalo original es no vacío.
También vale la recíproca.
En caso de empate original, compare tres perturbaciones con cuatro.
Las tres suman menos de $192$, las cuatro distintas suman más de $192$.
Así, todo intervalo original no vacío produce dos extremos levantados distintos.

Falta comprobar que la operación respeta (1).
En una suma de $h$ pesos nuevos distintos, las perturbaciones suman más de $(h-1)64$.
En efecto, las potencias restadas suman a lo sumo $63$.
Por tanto se pueden restar hasta $h-1$ pesos sin obtener una perturbación negativa.
Esto cubre $c-z_i,c-w_j$ y $n-c-v_k$.
También cubre $n-c-v_j+w_j$, que agrega otro peso.
En todas las expresiones la perturbación resulta menor que $D$.
Cada coordenada desciende así a su expresión original en (1).
El §3 prueba que los sitios descendidos forman un certificado. $\square$

Este descenso tolera ciclos persistentes.
El argumento usa el intervalo explícito y las sumas que determinan sus extremos.
No exige que cada sitio levantado represente una partición de los puntos.

## 6. Control

El [programa](control_coordenada_libre.py) calcula el numerador matroidal mediante soportes generadores.
Para las cajas usa inclusión y exclusión.
El [registro](coordenada_libre.log) recoge estas cuentas.

- Se tomaron las 4096 sextuplas de pesos originales entre uno y cuatro.
  Hubo 939 intervalos no vacíos, de los cuales 658 fueron puntuales.
  Los 1291 certificados originales se verificaron además enumerando los monomios.
- En los 1878 extremos perturbados se verificaron la serie y el descenso.
  En cada uno se halló un ciclo estricto y una entrada sin subconjunto correspondiente.
  Lo mismo se comprobó para los 211 certificados del §4 con $K=256$,
  salvo el descenso, que allí no se pide.
- Se comprobó el fallo interior del §5 con $K=3136$.

Los controles finitos no intervienen en las pruebas.
