---
title: "La conjetura de Stanley en corrango tres"
subtitle: "Una construcción para todo dual simple y extensiones ponderadas"
lang: es
date: "27 de noviembre de 2026"
---

# Resultado y alcance

**Teorema A.** Sea $M$ una matroide finita de corrango tres.
Si su dual es simple, su vector $h$ es una O-sucesión pura.

La demostración construye un ideal de monomios en tres variables.
La cantidad por grado reproduce el vector $h$.
Todos los monomios maximales tienen el mismo grado.
Una variante comprimida del Algoritmo D produce las etiquetas necesarias.

**Teorema B.** El Algoritmo D original termina bien para todo dual simple de rango tres.
La demostración reduce el posible primer fallo a una lista finita.
Dos programas independientes comprueban esa lista mediante aritmética entera.
La demostración del teorema A por D′ es enteramente matemática.

**Teorema C.** El resultado A persiste con cualquier peso común positivo.
También admite ciertas clases de pesos desiguales.
Una familia permite cualquier cantidad de puntos pesados, con pesos arbitrarios.
En esa familia, cada recta contiene hasta tres puntos, incluidos hasta dos pesados.
También tratamos haces, rectas colgantes y una clase excepcional.
Un criterio numérico aplica D′ directamente cuando los pesos son uno o dos.

Quedan abiertos los pesos arbitrarios en incidencia arbitraria.
Cada demostración recibió revisión independiente por IA, con código propio.
Falta revisión humana. No se atribuye prioridad bibliográfica.

# 1. Incidencias y tablero

Escribimos $N=M^*$. Su rango es tres.
Inicialmente $N$ es simple.
Sus puntos y rectas forman un espacio lineal finito no colineal.
Cada par de puntos determina exactamente una recta.
Dos rectas distintas comparten a lo sumo un punto.
Estas propiedades admiten matroides no representables sobre ningún cuerpo.

Elegimos una recta máxima $L_0$, con $K$ puntos.
Escribimos $n=|N|$ y $k=n-K$.
Para cada recta secundaria $L\ne L_0$, ponemos $m_L=|L|-1$.
Definimos
$$
 J=\max_{L\ne L_0}m_L-1,\quad
 \beta_i=\#\{L\ne L_0:m_L\ge i+1\},\quad b=\beta_0,
 \qquad R_i=\sum_{L\ne L_0}(m_L-i)^+ .
$$
Aquí $x^+=\max(x,0)$ y $R_{J+1}=0$.
Vale $R_i-R_{i+1}=\beta_i$.
El tablero contiene $K$ filas de longitud $k$.
Agregamos una fila de cada longitud entre $1$ y $k-1$.
Hay $n-s$ filas de longitud al menos $s$, para $1\le s\le k$.
Si $J=0$, bastan cadenas vacías. La sección 4 también cubre ese caso.

**Lema 1.** Para $J\ge1$ valen las siguientes desigualdades e identidades.
$$
 J\le\min(K-2,k-1),\qquad
 A:=Kk+\binom{k}{2}=2R_1+R_2+\cdots+R_J+b.
$$
Además, para $B=\beta_i$, $1\le i\le J$,
$$
 R_i-k\le\binom B2-iB. \tag{1}
$$
Finalmente,
$$
 b\ge\lfloor k/2\rfloor+\binom J2+J. \tag{2}
$$

*Prueba.* Una recta secundaria contiene hasta $K$ puntos.
Al menos $m_L$ son exteriores a $L_0$.
Esto da la primera cota.
Contemos los pares de puntos no contenidos en $L_0$.
Cada recta secundaria aporta $\binom{m_L+1}{2}$.
Su contribución a $2R_1+\cdots+R_J+b$ coincide por suma aritmética.

Para (1), tomemos las $B$ rectas con $m_L>i$.
Cada punto exterior con multiplicidad $v\ge1$ aporta $v-1$ repeticiones.
Se cumple $v-1\le\binom v2$.
Cada par de rectas puede contarse como máximo una vez.
Resulta $\sum m_L\le k+\binom B2$.
Restar $iB$ prueba (1).

Para (2), sea $L_1$ una recta secundaria con $J+2$ puntos.
Pongamos $a=|L_0\cap L_1|\in\{0,1\}$.
Cada par en $(L_0\setminus L_1)\times(L_1\setminus L_0)$ determina otra recta.
Sus intersecciones recuperan el par. Sumando $L_1$ obtenemos
$$b\ge(K-a)(J+2-a)+1\ge(K-1)(J+1)+1\ge(J+1)^2+1.$$
También $b+1\ge n$.
En efecto, sea $C$ la matriz binaria puntos por rectas.
Entonces $CC^t=\mathbf1\mathbf1^t+\operatorname{diag}(d_x-1)$.
Aquí $d_x$ cuenta las rectas por $x$.
La no colinealidad implica $d_x\ge2$.
Esta matriz es definida positiva y tiene rango $n$.
Luego existen al menos $n$ columnas.
En particular $b\ge k$. Promediando ambas cotas obtenemos (2). $\square$

# 2. La variante comprimida

Los niveles activos son $1,\dots,p$. Inicialmente $p=J$ y $\nu_i=R_i$.
La necesidad $\nu_i$ registra cuánto queda por pagar.
Las filas libres se ordenan por longitud decreciente $f_0,f_1,\ldots$.
Las filas de igual longitud conservan identidades distintas.

1. Si todas las necesidades son cero, terminamos.
   Una ronda con demanda positiva necesita la fila $f_p$.
2. Calculamos $u_i=\min(k,f_p+p-i)$ para $0\le i\le p$.
   Elegimos el prefijo máximo $1,\ldots,q$ con $\nu_i\ge u_i$.
3. Si $q>0$, pagamos $u_i$ a cada nivel del prefijo.
   Restamos esos pagos y retiramos las filas $f_0,\ldots,f_q$.
   El primer nivel necesita dos filas por etiqueta.
4. Los niveles $q+1,\ldots,p$ salen, en ese orden.
   Cada necesidad positiva recibe su valor restante como etiqueta final.
   Retiramos la menor fila libre suficiente, dos para el primer nivel.
   Cada fila retirada por una salida se llama *reserva*.
5. Los pagos positivos, ordenados por nivel, forman la cadena de esa ronda.
   Reemplazamos $p$ por $q$ y repetimos.

Siempre $u_i\le f_i$. Si $f_i<k$, las filas entre $i$ y $p$ tienen longitudes distintas.
Si $f_i=k$, la conclusión sale del mínimo.
Las diferencias $u_i-u_{i+1}$ pertenecen a $\{0,1\}$.
La igualdad sólo ocurre con ambas ofertas iguales a $k$.

El Algoritmo D original utiliza $f_i$ también para decidir y pagar su prefijo.
En las pruebas llamamos D′ a la variante aquí definida.

## 2.1. Siempre quedan suficientes filas

**Lema 2.** En ambos algoritmos existe $f_p$ al comenzar cualquier ronda con demanda positiva.
Suponemos completadas correctamente todas las rondas anteriores.
En D original, las rondas anteriores con todas las necesidades nulas son irrelevantes.

*Prueba.* Ponderamos doble el pago del nivel uno.
Sea $W$ la longitud retirada menos el pago ponderado acumulado.
Por el lema 1,
$$
 \text{demanda ponderada}+b=\text{área libre}+W. \tag{3}
$$
Cuando $q>0$, el desperdicio regular de D′ vale
$$
 (u_0-u_1)+\sum_{i=0}^q(f_i-u_i).
$$
Para D vale $f_0-f_1\le(u_0-u_1)+(f_0-u_0)$.
Usamos las ofertas auxiliares $u_i$ también para esta estimación de D.
Podemos considerar la primera ronda hipotética sin $f_p$.
Por inducción, $u_i$ estuvo definida en todas sus rondas anteriores.

La suma de los términos $u_0-u_1$ es a lo sumo $\lfloor k/2\rfloor$.
Su primer incremento exige $u_1<k$ y $f_p<k$.
Entonces hay hasta $p+f_p=u_1+1\le k$ filas libres.
Cada ronda con incremento consume dos filas como mínimo.

Distribuimos las restantes unidades de desperdicio entre reservas anteriores.
Si $f_i>u_i$, entonces $u_i=f_p+p-i$.
Hay $f_i-f_p-1$ longitudes estrictamente intermedias.
Como máximo $p-i-1$ están libres.
Ninguna salió regularmente mientras una fila mayor sobrevivía.
Por tanto existen al menos $f_i-u_i$ reservas intermedias.
Cargamos una unidad a cada reserva elegida, asociándola con la fila retirada $f_i$.
Para D basta cargar una cota superior.

Una salida que paga $v$ retirando longitud $w$ desperdicia $w-v$.
Cada longitud de $[v,w)$ identifica una reserva anterior.
En efecto, $w$ era la menor fila libre suficiente.
Cargamos esas unidades, asociándolas con la fila retirada de longitud $w$.
Para una reserva fija, sus cargos utilizan filas distintas y estrictamente mayores.

Supongamos ahora que sólo quedan $m\le p$ filas.
Hay $z\le J-p$ reservas anteriores, pues el primer nivel sigue activo.
Ninguna fila libre mide $k$.
De existir, sobrevivirían al menos $k-z\ge p+1$ filas, contando las menores.
Sea $X$ la cantidad de pares formados por una reserva y una fila libre mayor.
Toda longitud inferior a una fila libre está libre o reservada.
Ordenando las $m$ longitudes crecientes, resulta
$$
 \text{área libre}=\binom{m+1}{2}+X. \tag{4}
$$

Numeremos las reservas anteriores desde $\ell=1$. Fijemos la número $\ell$.
Consideremos la primera ronda posterior con hasta $p'$ filas libres mayores que ella.
Aquí $p'$ designa los niveles activos de esa ronda.
La ronda hipotética con $m\le p$ garantiza su existencia.
Antes, sólo las salidas posteriores podían cargar esa reserva.
Un cargo regular requeriría $f_{p'}$ estrictamente menor que la reserva.
Entonces habría hasta $p'$ filas mayores, contradiciendo la elección.
Si había $z'$ reservas al comenzar esa ronda, hubo hasta $z'-\ell$ cargos anteriores.
Esto incluye salidas posteriores dentro de la ronda donde nació la reserva.
Desde entonces quedan hasta $p'$ filas mayores.
Cada cargo posterior retira una diferente.
Las todavía libres aportan los pares pendientes de $X$.
En total corresponden hasta $z'-\ell+p'\le J-\ell$ unidades a esa reserva.
La última salida doble nunca precede a otra ronda activa.

Así obtenemos
$$
 W+X\le\lfloor k/2\rfloor+\sum_{\ell=1}^z(J-\ell)
 \le\lfloor k/2\rfloor+\binom J2-\binom p2.
$$
Por (2), (3) y (4), la demanda ponderada sería hasta $p-J\le0$.
Esto contradice la hipótesis de demanda positiva. $\square$

# 3. D′ siempre construye las cadenas

**Lema 3.** En D′, si $i\ge2$ está activo con $\nu_i>0$, entonces $\nu_{i-1}>\nu_i$.

*Prueba.* Inicialmente la diferencia es $\beta_{i-1}>0$.
En cada ronda anterior ambos niveles fueron regulares.
La diferencia actual es $\beta_{i-1}-c$.
Aquí $c$ cuenta rondas anteriores con $u_i<k$.
En la primera ronda todas las ofertas valen $k$, pues $K\ge J+2$.
Si hubo rondas anteriores, el nivel $i$ ya pagó esos $k$.

En una ronda contada quedan hasta $p+f_p=i+u_i$ filas.
Si faltan $d$ rondas contadas, incluyendo esa, se necesitan al menos $(i+1)d$ filas.
En cada ronda salen $f_0,\ldots,f_i$, todas distintas.
La etiqueta aporta por tanto $u_i\ge1+(i+1)(d-1)$.
Sumando las $c$ etiquetas y aplicando (1),
$$
 c+(i+1)\binom c2\le R_i-k\le\binom{\beta_i}{2}.
$$
Como $\beta_i\ge1$, esto exige $c<\beta_i\le\beta_{i-1}$.
La diferencia resulta positiva. $\square$

**Proposición 4.** D′ termina. Sus cadenas cumplen tres propiedades.

- Las etiquetas consecutivas decrecen estrictamente, salvo empates en $k$.
- Las etiquetas del nivel $i$ suman $R_i$.
- Cada etiqueta ocupa una fila distinta suficiente, dos para el primer nivel.

*Prueba.* Procedemos por inducción sobre las rondas.
El lema 2 garantiza las ofertas.
Si $q<p$, el primer nivel saliente tiene necesidad inferior a su oferta.
Por el lema 3, los restos positivos decrecen estrictamente y preceden a los ceros.
Las ofertas bajan a lo sumo una unidad. Cada resto positivo queda debajo de su oferta.
Así cada salida puede usar su fila $f_i$.
La salida del primer nivel dispone de $f_0,f_1$.
Estas asignaciones sobreviven al retiro regular y son disjuntas.
Elegir la menor suficiente preserva la factibilidad.
Si pertenecía a otro pedido, intercambiamos sus dos filas.
La fila alternativa del pedido actual alcanza para cualquier pedido posterior.
El doble retiro se trata como dos pedidos iguales.

Los pagos regulares obedecen el orden de las ofertas.
La primera salida positiva queda debajo de la última regular, cuando existe.
Las filas asignadas justifican la tercera propiedad.
Cada ronda regular consume al menos dos filas.
Una ronda sin prefijo termina el proceso.
Se pagan exactamente las necesidades iniciales, probando la segunda propiedad. $\square$

# 4. De las cadenas al vector $h$

Damos el paso completo para cualquiera de los dos algoritmos.
Sea $s$ un entero entre $1$ y $k$.
Construiremos una composición de $W_s=n-s$ en el piso $s$.
Cada cadena con primera etiqueta al menos $s$ aporta un ladrillo.
Su tamaño es uno más la cantidad de sus etiquetas mayores o iguales a $s$.
Agregamos unidades sueltas hasta completar $W_s$.
Esto es posible porque cada etiqueta ocupa una fila suficiente.
La primera ocupa dos. Hay exactamente $n-s$ filas suficientes.

Cada composición tiene al menos dos partes.
Con dos cadenas activas esto es inmediato.
Con una, su ladrillo mide hasta $J+1\le K-1<W_s$.
Entonces queda al menos una unidad suelta.
Sin cadenas, quedan $W_s\ge2$ unidades.

Ordenamos libremente los ladrillos iniciales y las unidades.
De $s$ a $s+1$, cada ladrillo pierde como máximo una unidad.
Las únicas etiquetas repetibles valen $k$, y aquí $s<k$.
Si hay pérdidas, cambiamos cada ladrillo afectado $w$ por $(w-1,1)$.
Para el último afectado sólo conservamos $w-1$.
Un ladrillo reducido a uno queda como unidad suelta.
Si ninguno pierde, quitamos una unidad suelta.
Existe porque el piso siguiente necesita una unidad menos, con idénticos ladrillos.
El proceso respeta tamaños y totales.

Un *corte* es una suma parcial interna de la composición.
En cada paso, todo corte nuevo es un corte anterior o su valor menos uno.
Antes de la última pérdida los bloques conservan su suma.
Los cortes internos introducidos allí terminan una unidad antes del extremo anterior.
Después de la última pérdida, los extremos retroceden una unidad.
La eliminación de una unidad suelta cumple la misma regla.

Para cortes $l$ y suma $W$, usamos la escalera entera
$$E=\bigcup_l [0,W-l)\times[0,l).$$
Sus vértices maximales son $(W-l-1,l-1)$, todos de grado $W-2$.
Cada corte del piso siguiente vale $l$ o $l-1$ para algún corte anterior $l$.
Su rectángulo queda contenido en el correspondiente rectángulo anterior.
Así las escaleras $E_s$ quedan anidadas.
Formamos el ideal
$$\Gamma=\bigcup_{s=1}^k E_s\times\{s-1\}.$$
El anidamiento garantiza cierre bajo divisibilidad.
Todo maximal de la unión proyecta a un vértice maximal de su piso.
Su grado es $W_s-2+s-1=n-3$.

Falta identificar las cantidades por grado.
Para una matroide $Q$ de rango $r$ y cardinal $m$, definimos
$$ Z_Q(x)=\sum_{A\text{ genera } Q}(x-1)^{|A|},\qquad
 H_Q(y)=y^m Z_Q(1/y)/(1-y)^r.$$
El complemento de un generador es independiente en $Q^*$.
Cada independiente $I$ contribuye $y^{|I|}(1-y)^{m-r-|I|}$.
Por la definición del vector $h$, su polinomio es $H_Q$.

Para $N$ simple de rango tres,
$$Z_N(x)=x^n-1-n(x-1)-\sum_L\big[x^{|L|}-1-|L|(x-1)\big].$$
En efecto, cada subconjunto no generador de tamaño mayor que uno determina una recta.
Sea $\lambda_m$ la cantidad de rectas con $m$ puntos.
En $(1-y)^3 H_N(y)$ aparece el término constante $1$.
El coeficiente de $y^{n-m}$ es $-\lambda_m$, para $2\le m\le n-1$.
Sólo quedan indeterminados los coeficientes en grados $n-1,n$.

Para una composición $(w_1,\ldots,w_d)$, con suma $W$, su escalera tiene polinomio $P_E$.
Escribiendo $l_0=0$ y $l_i=\sum_{a\le i}w_a$, la franja horizontal $[l_{i-1},l_i)$ mide $W-l_i$.
Al sumar las franjas, para $1\le i<d$, obtenemos
$$
 (1-y)^2 P_E(y)=\sum_{i<d}(y^{l_{i-1}}-y^{l_i})(1-y^{W-l_i})
                =1-\sum_{i=1}^d y^{W-w_i}+(d-1)y^W.
$$

Sea $t_c$ el número total de partes de tamaño $c$ entre todos los pisos.
Para $c\ge2$, las apariciones de ladrillos de tamaño al menos $c$ suman $R_{c-1}$.
Cada etiqueta del nivel $c-1$ cuenta un piso por cada unidad de su valor.
Por diferencia,
$$t_c=R_{c-1}-R_c=\#\{L\ne L_0:|L|\ge c+1\}.$$
Tomamos $R_i=0$ para $i>J$. La fórmula también vale para $c=1$.
En efecto, $\sum_c c t_c=\sum_s(n-s)=A$.
Los números propuestos suman el mismo total ponderado:
cada recta secundaria contribuye $1+\cdots+(|L|-1)=\binom{|L|}{2}$.

Multiplicamos cada polinomio de escalera por $y^{s-1}$ y sumamos.
Después de multiplicar por $(1-y)^3$, el término constante es $1$.
Los términos iniciales de las franjas aportan $1-y^k$.
Una parte de tamaño $c$ aporta $-y^{n-1-c}+y^{n-c}$.
Los términos restantes tienen grados $n-1,n$.
En grado $n-m$, para $2\le m\le n-1$, el coeficiente es
$$t_m-t_{m-1}-[m=K]=-\lambda_m.$$
Los corchetes expresan el indicador de una igualdad.
Así $(1-y)^3(P_\Gamma-H_N)$ únicamente puede contener los grados $n-1,n$.
Un múltiplo de $(1-y)^3$ de esa forma debe anularse.
Su factor lineal, después de extraer $y^{n-1}$, necesitaría una raíz triple.
Por tanto $P_\Gamma=H_N$. Esto termina la prueba del teorema A. $\square$

# 5. Terminación del D original

**Teorema B.** D original termina bien en todo espacio lineal finito de rango tres.

Damos una demostración asistida por computadora.
El último certificado finito usa sólo enteros.
El rango de $J$, el tamaño de las rectas y $n$ son arbitrarios.
El lema 2 ya garantiza la existencia de todas las ofertas.
Falta colocar las salidas con restos estrictamente decrecientes.

## 5.1. Dos garantías locales para una salida

Fijemos un par de niveles $j,i=j+1$, con $1\le j<J$.
Escribamos $B=\beta_i$, $d=J-j$, $c_0=B-d+1=B-J+i$.
Trabajamos en una ronda donde ambos niveles salen y $\nu_i>0$.
La primera ronda tiene ofertas $k$, diferencias $\beta_j$ y ninguna reserva.
En rondas posteriores necesariamente $R_i>k$.
De lo contrario, el nivel ya salió o pagó exactamente $k$.
Supondremos $R_i>k$ en las estimaciones siguientes.

**Garantía por diferencias.** Sea $c$ la cantidad de rondas anteriores regulares con $f_i<k$.
Sea $S$ el conjunto de reservas saltadas entre $f_j$ y $f_i$ durante esas rondas.
Mientras ambos niveles permanecen activos,
$$\nu_j-\nu_i=\beta_j-c-|S|.$$
En efecto, dos ofertas consecutivas de longitud $k$ coinciden.
Fuera de ese empate, difieren por uno más las longitudes faltantes estrictamente intermedias.
Las longitudes faltantes eran reservas.
Estos intervalos son disjuntos entre rondas, porque sus extremos inferiores fueron retirados regularmente.
Por esa misma razón, cada reserva de $S$ supera toda fila actualmente libre.

Sea $N_t$ el conjunto de reservas anteriores menores que alguna fila actualmente libre.
Entonces $|S|+|N_t|\le J-p$.
Si $c<c_0$, se cumple
$$\nu_j-\nu_i\ge\beta_j-c-|S|\ge J-j-|S|\ge1+|N_t|.$$ 
Usamos $\beta_j\ge B$ y $p\ge i$.
Denominamos *garantía por diferencias* a esta última desigualdad.
En la primera ronda también vale.

**Garantía por bloque.** Supongamos que en esta ronda y las anteriores $f_i=k$.
Hasta el nivel $i$, todas las ofertas fueron $k$.
Las diferencias entre niveles activos de ese prefijo siguen siendo las $\beta_j$ originales.
La garantía por bloque asigna a cada salida del prefijo su propia fila $k$.

**Combinación.** Basta una de ambas garantías para cada par saliente con resto inferior positivo.
Entonces los restos positivos forman un prefijo estrictamente decreciente.
Se comprueba desde el fondo. Un resto inferior positivo exige una diferencia positiva.
Sea $q+1$ el primer nivel saliente.
Si su resto es positivo, cabe estrictamente debajo de $f_{q+1}$ por definición de D.
Asignémosle esa fila, y también $f_0$ si es el primer nivel.
Si algún par usa bloque, asignemos sus propias filas a todo el prefijo saliente correspondiente.
Tomamos el mayor índice inferior $i$ entre esos pares.
El resto del primer nivel saliente es menor que $k$. Esto vale también para los siguientes.

Para cada salida positiva posterior, de nivel $e$, la garantía por diferencias asegura
$$\nu_{e-1}-\nu_e\ge1+|N_t|.$$
En $[\nu_e,\nu_{e-1})$ existe una fila libre.
Cada longitud del intervalo es menor que $f_{q+1}$.
Las ausentes estaban reservadas y pertenecen a $N_t$.
Los intervalos son disjuntos y quedan debajo de las filas ya asignadas al prefijo.
Sobreviven al paso regular. El intercambio de la proposición 4 justifica la elección voraz.
Por inducción basta establecer estas garantías para cada par.

## 5.2. Vida de un nivel y primeras rondas

Escribamos
$$
 F_i(c)=c+(i+1)\binom c2,\qquad H=\lceil R_i/k\rceil-1\ge1.
$$
Definimos $q_h=\max\{\ell:R_\ell\ge hk\}$ para $1\le h\le H$.
Son alturas calculadas sobre los datos iniciales. Todas satisfacen $q_h\ge i$.
La primera ronda tiene exactamente $q_1$ niveles regulares.
Sus salidas reciben filas exactas de longitud menor que $k$.
Los restos originales son distintos y $q_1\ge i\ge2$, evitando el doble retiro.

Si hubo $c$ rondas regulares de escalera en el nivel $i$, entonces
$$k+F_i(c)\le R_i. \tag{5}$$
La primera ronda aporta $k$.
Al llegar a una oferta $f_i<k$ quedan hasta $i+f_i$ filas.
Contar las rondas restantes de escalera prueba (5), como en el lema 3.

Definimos para $Q\ge q_1$ entero
$$
 G_k(t,Q)=\sum_{h=0}^{t-1}\max\{1,k-\max(0,h(Q+1)-1)\}.
$$
Si el nivel $i$ fue regular durante $t$ rondas, $R_i\ge G_k(t,Q)$.
Antes de su etiqueta número $h+1$, desaparecieron hasta $h(Q+1)$ filas regulares.
Además hubo hasta $J-i$ reservas.
La fila ofrecida ocupa, originalmente, un índice hasta $h(Q+1)+J$, contando desde cero.
La fila original de índice $v$ mide $k-\max(0,v-K+1)$.
Usar $K\ge J+2$ da la cota indicada.
Si $c\ge c_0>0$, hubo al menos $c_0+1$ rondas regulares, contando la primera.

Para controlar el bloque definimos
$$ M_H=H+q_1+\sum_{h=1}^{H-1}q_h+i+1. \tag{6}$$
Si $M_H\le K$, rige la garantía por bloque en cada salida relevante.
Demostremos esto suponiendo exitosas las rondas anteriores a la ronda estudiada.
En las rondas $h\le H$ el prefijo previsto paga $k$ exactamente hasta $q_h$.
Para comprobarlo inductivamente, antes de la ronda $t\ge2$ el consumo regular es
$\sum_{h<t}(q_h+1)$.
Las reservas de longitud $k$ son hasta $q_1-q_{t-1}$.
Las de la primera ronda tienen longitud menor.
Según (6), para $2\le t\le H+1$ quedan al menos
$$
 i+1+(H+1-t)+\sum_{h=t-1}^{H-1}q_h
$$
filas de bloque. En $t\le H$ alcanzan hasta el índice $q_t+1$.
Los niveles activos pagaron $(t-1)k$ anteriormente.
El primer impagable, si existe, es entonces exactamente $q_t+1$.
Esto completa la inducción. En $H+1$ sobreviven al menos $i+1$ filas de bloque.
Si $R_i=(H+1)k$, el nivel $i$ paga exactamente su saldo.
En otro caso sale en esa ronda, pues las necesidades del prefijo siguen estrictamente ordenadas.
En ambos casos pierde toda necesidad positiva. Esto prueba la garantía.

Por consiguiente, un par sin certificar exigiría simultáneamente
$$
 M_H>J+2,\qquad
 R_i\ge k+F_i(c_0),\qquad R_i\ge G_k(c_0+1,q_1), \tag{7}
$$
una vez establecido $c_0>0$. Las dos últimas desigualdades son necesarias si $c\ge c_0$.
Las secciones siguientes demuestran que tal par es imposible.

## 5.3. Una cota conjunta para todas las alturas

Sean $k$ multiplicidades exteriores enteras no negativas, con suma $v$.
La menor suma posible de pares internos es
$$
 C_k(v)=k\binom a2+a r=\sum_{h\ge1}(v-hk)^+,
 \qquad v=ak+r,\quad 0\le r<k .
$$
Mover una unidad entre dos multiplicidades separadas por al menos dos reduce los pares.
El mínimo se alcanza con $k-r$ multiplicidades $a$ y las restantes $a+1$.
Esto prueba ambas fórmulas. Sea $P_B$ el mayor $v$ con $C_k(v)\le\binom B2$.

**Lema de ampliación.** Si $\ell\ge i$ y $R_\ell\ge hk$, con $h\ge1$, entonces
$$ hk+\ell B\le P_B. \tag{8}$$

*Prueba.* Hay $s=\beta_\ell\le B$ rectas con $m_L>\ell$.
Sus incidencias exteriores suman al menos $R_\ell+\ell s$.
Sus pares internos por punto suman hasta $\binom s2$, por unicidad de intersección.
Descartando incidencias podemos dejar exactamente $v=hk+\ell s$.
Trabajamos ahora con multiplicidades numéricas.
Si $s<B$, aumentemos en uno cada una de las $\ell$ multiplicidades menores.
Existen, pues $\ell\le J<k$.
El costo adicional en pares es como máximo $\ell v/k$.
Por Cauchy, $v(v-k)\le ks(s-1)$.
Como $v-k\ge\ell s$, resulta $\ell v/k\le s-1$.
El presupuesto nuevo $\binom{s+1}{2}$ alcanza.
Repetimos hasta $s=B$, manteniendo la suma $hk+\ell s$ en cada paso.
Esto prueba (8) sin suponer realización geométrica de las multiplicidades ampliadas. $\square$

En particular $q_h\le(P_B-hk)/B$.
Además $2q_1\le B-1$ por (1), aplicada en $q_1$, pues $R_{q_1}\ge k$.
Para la pareja examinada, $R_i+iB\le P_B$ directamente por incidencias.
Por la fórmula para $C_k$,
$$
 \sum_{h=1}^H q_h\le (B-1)/2. \tag{9}
$$
Para $H\ge2$, también
$$
 q_1\le (P_B-k)/B\le (B-1)/H. \tag{10}
$$
En efecto, $P_B\ge Hk$. Entonces
$\sum_{h=1}^{H-1}(P_B-hk)\ge H(P_B-k)/2$.
La diferencia es $(H/2-1)(P_B-Hk)\ge0$.

Dos consecuencias numéricas serán decisivas.
Por (9) y $q_h\ge i$,
$$q_1+\sum_{h<H}q_h\le B-1-Hi.$$
Para verlo, cada suma se obtiene quitando términos de dos copias de (9).
Se quitan $q_2,\ldots,q_H$ de una copia y $q_H$ de la otra.
Esto vale también para $H=1$.
Por (6), si falla la garantía de bloque, necesariamente
$$ c_0=B-J+i\ge H(i-1)+3. \tag{11}$$
En particular $B>J$.
Además $q_1^2<k$. En efecto, pongamos $s=\beta_{q_1}$.
Hay al menos $k+q_1s$ incidencias y hasta $\binom s2$ pares.
Cauchy da $(k+q_1s)q_1s\le ks(s-1)$, que implica la afirmación.

Si $B\ge3d$, entonces $c_0=B-d+1$ y $c_0-1\ge2B/3$.
Como $i+1\ge3$, resulta $F_i(c_0)> (2/3)B^2>dB\ge R_i$.
De aquí en adelante basta $B<3d<3k$.

## 5.4. Eliminación del rango infinito

**Caso $H=1$.** Si falla el bloque, $M_1=q_1+i+2>J+2$ implica $q_1\ge d$.
Por (1), $B\ge2d+1$ y $c_0>B/2$ con $c_0-1\ge B/2$.
Como $R_i\le2k$, resulta $R_i-k\le R_i/2\le dB/2<B^2/4$.
Pero $F_i(c_0)\ge3\binom{c_0}{2}>3B^2/8$.
Contradice (7).

**Caso $H\ge2$.** Si falla el bloque, (6), (9) y (10) dan
$$
 c_0-1>(B-1)(1/2-1/H)-(H-1). \tag{12}
$$
En detalle, $J\le H+q_1+\sum_{h<H}q_h+i-2$.
Sustituir (9) y (10) deja incluso una unidad adicional en (12).
Por $P_B\ge Hk$ y $B<3k$,
$$ B(B-1)\ge k H(H-1),\qquad B-1>H(H-1)/3. $$

Si $H\ge16$, (12) implica
$c_0-1>(B-1)(1/2-4/H)\ge(B-1)/4$.
Por (10) y $R_i\le P_B-iB$, se obtiene $R_i-k\le B(B-1)/H$.
Pero
$$
 F_i(c_0)>3(B-1)^2/32\ge B(B-1)/16\ge R_i-k.
$$
Aquí $B\ge3$, pues $R_i>k$ en (1).
Contradicción. Restan $2\le H\le15$.

Si $c_0<2H$, (11) excluye $H=2$. Para $3\le H\le15$, (12) implica
$$B-1<(3H-2)/(1/2-1/H)\le100.$$
Para la última desigualdad basta $6H^2-104H+200\le0$.
Este polinomio convexo es negativo en ambos extremos del intervalo.
En particular $B\le101$.
Además $Hk<R_i\le dB<B^2$, pues $J<B$.
En este caso basta $2k<101^2$.

Si $c_0\ge2H$, (7) implica $G_k(2H+1,q_1)\le(H+1)k$.
Conservar los términos $k+1-h(q_1+1)$, para $1\le h\le2H$, da
$$
 k\le(2H+1)(q_1+1)-2.
$$
Como $q_1<\sqrt{k}$, esto fuerza $\sqrt{k}<2H+2$.
En efecto, para $x\ge2H+2$, $x^2>(2H+1)(x+1)-2$.
Entonces $k<(2H+2)^2\le1024$.

Quedó un conjunto finito.
Cada posible falla tendría $2\le H\le15$, $B<3k$ y $B>J$.
Además tendría $k\le1024$, o bien $B\le101$ con $2k<101^2$.

## 5.5. Certificado finito

El programa principal recorre los enteros $1\le k\le5100$.
Con $k\le1024$ recorre $1\le B<3k$.
Con $k>1024$ alcanza recorrer $1\le B\le101$.
Para cada $H=2,\ldots,15$ calcula
$$
 Q_h=\min\!\left(\left\lfloor(B-1)/2\right\rfloor,
                   \left\lfloor(P_B-hk)/B\right\rfloor\right).
$$
Todo caso posible requiere $Q_h\ge q_h\ge i\ge2$.
Podemos detener ese recorrido cuando $Q_H<2$.
Por (6), una falla implica $J-i\le A_0$, donde
$$
 A_0=\min\left(k-3,B-3,H+Q_1+\sum_{h<H}Q_h-2\right).
$$
Los primeros términos usan $J<k$, $J<B$ e $i\ge2$.
Por (11) valen las cotas
$$
 c_0\ge c_*:=\max(H+3,B-A_0),
 \qquad
 R_i\le U:=\min((H+1)k,P_B-2B,(A_0+1)B).
$$
Si $U\le Hk$, el perfil es imposible.
Para los demás, (7) exigiría **ambas** desigualdades
$$
 k+c_*+3\binom{c_*}{2}\le U,\qquad G_k(c_*+1,Q_1)\le U. \tag{13}
$$
Estas pruebas simultáneas cubren todos los índices $i\ge2$.
La función $G$ crece con el número de rondas y decrece con $Q$.

El programa Python encontró **19.413.635** ternas $(H,k,B)$ con $U>Hk$.
En todas, alguna desigualdad de (13) falla.
El registro conserva los conteos por $H$ y por desigualdad.
Un segundo programa usa C++ y recorre el índice $i$ explícitamente.
También calcula $P_B$ por sumas sucesivas y $G$ término por término.
Obtuvo **352.392.950** cuaternas con intervalo no vacío y cero excepciones.
Los totales difieren porque los programas enumeran objetos diferentes.

La fórmula usada en Python para $P_B$ también es exacta.
Elegimos el mayor $a$ con $k\binom a2\le\binom B2$ mediante raíz cuadrada entera.
Como $a\ge1$, resulta
$$P_B=ka+\left\lfloor\bigl(\binom B2-k\binom a2\bigr)/a\right\rfloor.$$
Para $G$, la suma comprende una progresión aritmética y una cola de unos.
El código y las salidas integrales están en el paquete de controles.

Esto excluye toda primera ronda fallida.
D original consume filas en cada ronda con prefijo regular.
Una ronda sin prefijo lo termina.
Así D termina bien en cualquier espacio lineal finito de rango tres. $\square$

## 5.6. Control analítico del caso sugerido

El propio lema 1 descarta el caso $\beta_2=4$, $R_2=k+1$.
En efecto, (1) daría $R_2-k\le6-8=-2$.
Ese caso no corresponde a un espacio lineal.

Más generalmente, si $R_i>k$, escribamos $B=2j+4+a$ con $a\ge0$.
Esto es posible por (1) e $i=j+1$.
Por sustitución,
$$F_i(a+2)-B(B-2j-3)/2=2+((j+3)a+(j+1)a^2)/2>0.$$
Por (1) y (5), $c\le a+1=B-2j-3$.
Si $J\le3j+3$, esto implica $c<c_0$.
Todos los pares lo satisfacen cuando $J\le6$.
Esta prueba local prescinde del certificado numérico.

# 6. Duales con clases paralelas

Una clase paralela se representa mediante un punto de peso entero positivo.
Las rectas ahora pertenecen a la simplificación de $N$.
Podemos suprimir lazos en $N$.
Cada lazo multiplica $Z_N(x)$ por $x$ y aumenta el cardinal en uno.
Por la fórmula de la sección 4, $H_N$ permanece igual.
Trabajamos con $N$ sin lazos.

## 6.1. Escala común

**Proposición 5.** Reemplazar cada elemento por $b$ copias paralelas preserva cualquier certificado puro.
Para rango $r$ se usa un certificado inicial en $r$ variables.
Denotemos el resultado por $N[b]$ y escribamos $[b]_y=1+\cdots+y^{b-1}$.

*Prueba.* Agrupemos los generadores según sus elementos originales presentes.
Cada elemento presente aporta $x^b-1$, por el binomio.
Por tanto $Z_{N[b]}(x)=Z_N(x^b)$. La sección 4 da
$$ H_{N[b]}(y)=[b]_y^r H_N(y^b).$$
Para un ideal puro $I\subseteq\mathbb N^r$ tomamos
$$ I[b]=\{bu+v:u\in I,\ 0\le v_j<b\}.$$
Disminuir coordenadas disminuye sus cocientes enteros.
Los maximales son $bu+(b-1)\mathbf1$ para $u$ maximal de $I$.
Tienen igual grado.
La unicidad del cociente y resto da el polinomio requerido. $\square$

Esto cubre todo peso común sobre cualquier simplificación de rango tres.

## 6.2. Cómo agregar una clase

Sea $p$ una clase entera de peso $a$, y $Q=N-p$ con cardinal $W$.
Contraemos un representante de $p$ y borramos sus demás copias.
La matroide resultante $P$ tiene rango dos.
Sus clases son los grupos de puntos restantes sobre cada recta por $p$.
Sean $w_1,\ldots,w_e$ sus pesos, en cualquier orden.
Hay al menos dos grupos, pues $N$ tiene rango tres.
La escalera $E$ de esos pesos realiza $H_P$.
En efecto, $Z_P(x)=x^W-\sum x^{w_i}+e-1$.
Cada generador toca al menos dos grupos.
La suma por franjas de la sección 4 da exactamente $H_P$.

Si $Q$ tiene rango tres, entonces
$$ Z_N(x)=Z_Q(x)+(x^a-1)Z_P(x),\qquad
 H_N(y)=y^a H_Q(y)+[a]_y H_P(y). \tag{14}$$
Los generadores sin $p$ forman el primer término.
Los demás eligen una parte no vacía de $p$ y un generador de $P$.
Si $Q$ tiene rango dos, desaparece el primer término.
En ese caso $Q=P$, porque $p$ aumenta el rango de todo generador de $Q$.

Supongamos que $I$ realiza $H_Q$, con maximales de grado $W-3$.
Si su sección $z=0$ cabe en $E$, formamos
$$ (E\times\{0,\ldots,a-1\})\ \cup\ (I+(0,0,a)). \tag{15}$$
La inclusión garantiza el cierre por divisores en la unión.
Cada punto inferior alcanza una esquina a altura $a-1$.
Cada punto superior alcanza un maximal trasladado.
Ambos tienen grado $W+a-3$. Por (14), obtenemos $H_N$.
Si $Q$ tiene rango dos, basta el primer bloque de (15).

**Regla para comparar escaleras.** Una celda $(x,y)$ pertenece a $E$ si y sólo si
$[y+1,W-x-1]$ contiene un corte interno.
Si $\max w_i\le A+1$, entonces $E$ contiene todo el triángulo $x+y\le W-A-2$.
Cada intervalo pertinente tiene al menos $A+1$ enteros interiores.
Ninguna corrida sin corte contiene tantos enteros, incluidos los extremos cercanos a cero y $W$.

## 6.3. Arbitrariamente muchos pesos distintos

**Teorema C1.** Supongamos que todas las rectas contienen hasta tres puntos.
Supongamos también que cada recta contiene hasta dos puntos pesados.
Llamamos pesado a un punto de peso mayor que uno.
Entonces $H_N$ admite un ideal puro.

*Prueba.* Borramos centros por peso decreciente, hasta dejar rango dos.
Borrar una clase reduce el rango a lo sumo uno, garantizando esa terminación.
En cada etapa ordenamos arbitrariamente los grupos por el centro.
Sea $A$ el peso del próximo centro, cuando exista.
Si el centro actual es pesado, un grupo doble contiene algún punto unitario.
Cada punto restante pesa hasta $A$, por la regla de borrado.
Entonces cada grupo pesa hasta $A+1$.
Si el centro actual pesa uno, todos los restantes son unitarios.
También entonces cada grupo pesa hasta $A+1=2$.
La escalera siguiente tiene grado máximo $W-A-2$.
La regla anterior garantiza su inclusión en la escalera actual.
Apilarlas con sus espesores respectivos aplica (14) sucesivamente.
Cada maximal tiene grado $|N|-3$, como en (15). $\square$

**Teorema C2.** Supongamos que todas las rectas con al menos tres puntos pasan por $p$.
Todos los puntos, incluido $p$, admiten pesos arbitrarios. Entonces $H_N$ admite un ideal puro.

*Prueba.* Particionamos los puntos distintos de $p$ en grupos por sus rectas con $p$.
Ordenamos los grupos y sus puntos arbitrariamente.
Borramos los grupos completos en ese orden, exceptuando el último.
Después queda una recta. Antes de cada borrado queda rango tres.
Para un centro $x$, el primer grupo de contracción contiene $p$ y su rama restante.
Después vienen, individualmente, los puntos de las ramas futuras en orden.
Unir dos de ellos en otra clase exigiría una recta triple sin $p$.

Sea $y$ el próximo centro, de peso $A$.
Si sigue en la misma rama, la primera parte disminuye en $A$.
Los demás pesos conservan el orden.
Por eso cada corte nuevo más $A$ era un corte interno anterior.
Si cambia de rama, la composición anterior empieza con el peso de $p$.
Le siguen $y$, sus compañeros de rama y las ramas futuras.
La composición nueva agrupa primero a $p$ con esos compañeros, omitiendo $y$.
Otra vez, cada corte nuevo más $A$ era un corte anterior.
En ambos casos, su rectángulo tiene igual ancho y menor altura.
Las escaleras se anidan. Aplicar (14) por etapas termina la prueba. $\square$

## 6.4. Una clase excepcional y dos rectas largas

**Teorema C3.** Sea $p$ de peso arbitrario y sean los demás pesos unitarios.
Supongamos que por $p$ pasan hasta dos rectas con más de tres puntos distintos.
Entonces $H_N$ tiene un ideal puro.
Las rectas fuera de $p$ tienen tamaños arbitrarios.

*Prueba.* La sección 6.2 resuelve el caso donde $Q=N-p$ tiene rango dos.
Supongamos rango tres. Ordenemos los grupos de la contracción por tamaño.
Sean $g_1,g_2$ los dos mayores.
Sean $K_1,K_2$ los tamaños de las dos mayores rectas de $Q$, contando empates.
Un grupo con dos o más puntos es una recta de $Q$.
Grupos distintos de esos tamaños dan rectas distintas.
Así $g_1\le K_1$ y $g_2\le K_2$, incluyendo grupos unitarios.

El certificado de la sección 4 para $Q$ tiene altura hasta $W-K_1-1$.
Si $K_2\ge3$, alguna cadena alcanza el nivel $K_2-2$.
En efecto, en ese nivel $R_{K_2-2}>0$.
Su ladrillo inicial mide $K_2-1$. Lo colocamos primero.
Si $K_2=2$, todas las partes son unitarias.
En ambos casos, una coordenada horizontal del primer piso alcanza hasta $W-K_2-1$.
El anidamiento extiende esa cota a todos los pisos.

Permutamos los ejes para proyectar sobre esas dos coordenadas, en ese orden.
Entonces $x\le W-g_1-1$, $y\le W-g_2-1$ y $x+y\le W-3$.
En la escalera de $P$ colocamos $g_1$ primero y $g_2$ último.
Los cortes extremos son $g_1$ y $W-g_2$.
El intervalo $[y+1,W-x-1]$ tiene al menos dos enteros.
Interseca el intervalo entre los cortes extremos, por las cotas anteriores.
Si contiene un extremo, ya contiene un corte.
En otro caso queda estrictamente entre ambos.
Los grupos interiores tienen tamaño hasta dos, garantizando algún corte.
La sección del ideal cabe en $E$. Aplicamos (15). $\square$

## 6.5. Una clase excepcional sobre un núcleo con rectas triples

**Teorema C4.** Sea $Q=N-p$ simple de rango tres, con rectas de hasta tres puntos.
Entonces $p$ admite cualquier peso, con cualquier cantidad de rectas incidentes.

*Prueba.* Escribamos $d=W-3$ y sea $t$ la cantidad de rectas triples de $Q$.
El dual comparte con la matroide uniforme todos los independientes de tamaño menor que $d$.
Sus complementos tienen al menos cuatro puntos y generan $Q$.
En tamaño $d$ faltan exactamente $t$ independientes.
Hasta grado $d$, el polinomio uniforme coincide con $(1-y)^{-3}$.
En efecto, en $\sum_s\binom Ws y^s(1-y)^{d-s}$ basta truncar en $s=d$.
La suma sin truncar es $(1-y)^{d-W}$, por el binomio.
Así debemos quitar exactamente $t$ monomios del grado $d$ del ideal completo truncado.

Los grupos de $P$ tienen tamaño hasta tres.
El intervalo de la sección 6.2 contiene algún corte si $x+y\le d-1$.
En grado $d$ contiene dos enteros.
Faltan ambos cortes precisamente dentro de una parte triple.
Cada parte triple exige quitar un monomio de grado $d$ con $z=0$.
Estas partes son rectas triples distintas de $Q$. Hay como máximo $t$.

Quitamos esos monomios y completamos $t$ eliminaciones usando exponentes pares de $z$.
El número disponible es $\lfloor(W-1)^2/4\rfloor$, sumando $d-2s+1$.
Cada recta triple ocupa tres pares distintos. Por eso $t\le\lfloor W(W-1)/6\rfloor$.
La primera capacidad alcanza esa cota porque $W\ge3$.
Cada monomio de grado $d-1$ alcanza otro con exponente impar de $z$.
Multiplicamos por $z$ si su exponente es par, y por $x$ cuando es impar.
Ese múltiplo sobrevive. Los grados inferiores pueden alcanzar grado $d-1$.
Cuando $d=0$, tenemos $t=0$ y conservamos el monomio constante.
Así obtenemos el certificado puro con sección compatible. Aplicamos (15). $\square$

En C3 y C4, los demás puntos también admiten un peso común $b$.
Dilatamos el ideal de $Q$ en tres coordenadas y la escalera en dos.
Multiplicar sus cortes por $b$ produce exactamente esa escalera dilatada.
La sección compatible sigue incluida al tomar cocientes enteros por $b$.
El pegado (15) admite cualquier $a$, incluso si $b$ no divide a $a$.

## 6.6. Adjunción reiterada de rectas ponderadas

**Teorema C5.** Partamos de un núcleo simple de rango tres y pesos unitarios.
Cada paso agrega una recta que comparte exactamente un punto anterior $p$.
Sus puntos nuevos tienen pesos positivos arbitrarios.
Los restantes pares que involucran puntos nuevos definen rectas de dos puntos.
Entonces cualquier secuencia finita de esos pasos preserva la conclusión de Stanley.
El punto de anclaje puede pertenecer a una rama agregada anteriormente.

*Prueba.* Para escaleras de totales $W$ y $W-A$, basta comparar sus cortes.
Si cada corte superior $l'$ tiene algún corte inferior en $[l',l'+A]$, hay inclusión.
En efecto, la esquina inferior correspondiente domina a la esquina superior.

Ordenemos los puntos nuevos $x_1,\ldots,x_t$ y borrémoslos en ese orden.
Al llegar a $x_t$, cada grupo exterior consiste en un único punto anterior.
Para la primera adjunción, sus pesos unitarios producen la escalera triangular completa hasta grado $W-2$.
Contiene la sección del núcleo, de grado máximo $W-3$.
Elegimos cualquier orden de esos puntos anteriores.

En $x_r$ conservamos el mismo orden exterior.
Reemplazamos la parte de $p$ por $p,x_{r+1},\ldots,x_t$, sumando sus pesos.
Al pasar a $x_{r+1}$ solamente esa parte disminuye, en el peso siguiente $A$.
Cada corte nuevo coincide con el anterior o con ese corte menos $A$.
Las escaleras se anidan. Aplicar (15) en orden inverso completa la primera rama.
El certificado obtenido tiene como sección inicial la escalera del centro real $x_1$.

Para cualquier adjunción posterior, sea $y$ el primer centro del certificado anterior.
Conservamos sus grupos ordenados $C_1,\ldots,C_e$.
Al preparar la contracción por la nueva $x_t$, ordenamos los puntos anteriores comenzando por $y$.
Luego colocamos consecutivamente los miembros de cada $C_i$.
Cada corte anterior $l'$ reaparece como corte nuevo inferior $a_y+l'$.
Es interno, pues aún quedan puntos tras cualquier corte superior.
Por el criterio de cortes, esta escalera contiene la sección inicial anterior.
El resto de la rama se construye como antes.
La inducción completa la prueba. $\square$

## 6.7. Aplicación directa de D′ a pesos uno y dos

**Teorema C6.** Supongamos que cada peso pertenece a $\{1,2\}$.
Sea $n$ el peso total. Elegimos $L_0$ de peso máximo $K$ y ponemos $k=n-K$.
Definimos $m_L=w(L)-1$ mediante el peso $w(L)$ de cada recta secundaria.
Usamos las definiciones iniciales de $J,\beta_i,R_i,b$ sobre estos valores.
Sea $d_p$ el número de rectas por el punto $p$.
Si $1\le J<k$ y
$$ b'=b-\sum_{a_p=2}(d_p-1)\ge\lfloor k/2\rfloor+\binom J2+J-1,$$
D′ construye un ideal puro que realiza $H_N$.

*Prueba.* Cada par de elementos situados en puntos distintos determina una recta.
El par interno de un punto doble aparece $d_p$ veces.
Por tanto $\sum_L\binom{w(L)}2=\binom n2+\sum_{a_p=2}(d_p-1)$, incluyendo todas las rectas.
Restamos la contribución de $L_0$.
Como en el lema 1, el área del tablero es la demanda inicial más $b'$.

Para $i\ge2$, pongamos $s=\beta_i$.
Cada recta relevante pierde hasta dos elementos al quitar $L_0$.
Dos rectas relevantes comparten como máximo dos elementos.
Contando su unión exterior,
$$ k\ge\sum_{m_L>i}(m_L-1)-2\binom s2,\qquad
 R_i-k\le 2\binom s2-(i-1)s.$$
La prueba de vida del lema 3 utiliza sólo filas previamente retiradas.
Sigue dando $c+(i+1)\binom c2\le R_i-k$ después de la primera ronda.
Así $c<s$, pues $i+1\ge3$.
Entonces las necesidades decrecen estrictamente sobre cada nivel inferior positivo.
Esto se establece antes de verificar la disponibilidad actual.
En particular, cualquier demanda positiva exige $\nu_1>0$.

El presupuesto del enunciado permite una unidad menos que (2).
La misma contabilidad del lema 2 acota la demanda en $p-J+1\le1$ ante un agotamiento.
Pero $\nu_1>0$ exige al menos dos unidades ponderadas. Contradicción.
La asignación de salidas de la proposición 4 produce las cadenas.
Los pasos de la sección 4 conservan divisibilidad y pureza.

Falta verificar el polinomio con pesos.
Contando soportes dentro de rectas, para alguna constante $D$,
$$
 (1-y)^3H_N(y)
 =1-\sum_L y^{n-w(L)}+\sum_p(d_p-1)y^{n-a_p}+D y^n .
$$
Cada soporte no generador con dos puntos distintos determina una recta.
Cada soporte no vacío contenido en $p$ fue contado $d_p$ veces.
El vacío sólo modifica la constante de $Z_N$, explicando el último término.
Los términos de puntos empiezan en grado $n-2$.
En la pila construida, para $c\ge2$, todavía vale
$t_c=\#\{L\ne L_0:w(L)\ge c+1\}$, por diferencia de niveles.
Hasta grado $n-3$, las franjas requieren únicamente esos $t_c$.
Así ambos numeradores coinciden hasta $n-3$.
Multiplicar por $(1-y)^{-3}$ preserva esa coincidencia.
Ambos polinomios tienen grado a lo sumo $n-3$. Esto demuestra C6. $\square$

Por ejemplo, tomemos los seis cruces de cuatro rectas reales en posición general.
Agregamos cuatro puntos libres, evitando colinealidades nuevas.
Damos peso dos a los tres cruces sobre una recta.
Los otros siete puntos pesan uno.
Hay cuatro rectas triples y 33 ordinarias.
Así $n=13$, $K=6$, $k=7$, $J=2$ y $b=36$.
Cada punto doble pertenece a siete rectas.
Entonces $b'=18$ supera el umbral 5.
El ideal construido tiene 239 monomios.
La recta con tres puntos pesados queda fuera de C1.

# 7. Intentos, contraejemplos y alcance del control

**Exigir (S1*) en todos los niveles.** El criterio es demasiado fuerte.
Un sondeo construyó 4.500 espacios mediante incidencias explícitas.
Encontró 3.970 pares fuera del criterio.
Cada construcción completa los pares restantes mediante rectas ordinarias.
Las rectas declaradas nunca comparten dos puntos.

**Reservar bloque para toda la ronda.** Un criterio inicial cubrió 3.968 de esos 3.970 pares.
Los dos restantes aparecen en un mismo espacio de 120 puntos.
Tiene 16 rectas distinguidas con 15 puntos cada una.
Sus puntos son los pares de índices de recta.
Cada recta contiene los 15 pares incidentes a su índice.
Los pares de puntos no cubiertos forman rectas ordinarias.
El archivo de incidencias permite reconstruirlo.
La garantía mixta de la sección 5 sólo exige bloque hasta el nivel pertinente.
El certificado final también utiliza la cota de vida.

**Identificar D y D′ por sus etiquetas.** Las corridas difieren en un plano proyectivo.
En $\mathrm{PG}(2,5)$, D paga $(14,7)$ en la quinta ronda.
D′ paga $(13,7)$.
D utiliza siete rondas y D′ utiliza ocho.
El control reconstruye el plano por coordenadas sobre el cuerpo de cinco elementos.

**Agregar un peso conservando un certificado fijo.** Tomemos tres rectas cuádruples concurrentes en $p$.
Sus otros nueve puntos son distintos. Completamos con rectas ordinarias.
Borrar $p$ deja tres triples disjuntos. D produce una sola cadena con etiqueta 2.
Colocar primero ese ladrillo produce los pisos
$(2,1,1,1,1,1,1)$, $(2,1,1,1,1,1)$ y después únicamente unidades.
La contracción tiene composición $(3,3,3)$, con cortes 3 y 6.
Su escalera excluye $(0,6),(3,3),(6,0)$.
La sección horizontal del primer piso contiene $(0,6)$.
El cuarto piso tiene altura tres y contiene $(3,0)$ y $(0,3)$.
Así las dos proyecciones con eje vertical contienen $(3,3)$.
La simetría de la escalera descarta las seis permutaciones de ejes.
El teorema C4 construye otro ideal que sí permite ese pegado.

**Pesos generales.** La identidad (14) siempre vale.
Para usar (15), todavía falta construir una sección compatible para cada contracción.
La prueba de D cuenta pares de puntos distintos con pesos unitarios.
Las clases paralelas cambian los generadores y los espesores requeridos.
La dilatación común no permite elegir independientemente esos espesores.
No obtuvimos una construcción universal ni un contraejemplo a Stanley.
Los corrangos mayores quedan fuera del resultado.

## Controles y procedencia

Los controles iniciales usaron la revisión `b2724c11b219bb4fb085828dbe42a077cd58499a`.
El repositorio es el punto de partida de esta investigación. [Repositorio, revisión exacta](https://github.com/alandaitch/stanley-corank3/tree/b2724c11b219bb4fb085828dbe42a077cd58499a)

- `virtual_d.py casos` verificó las 26 pilas previstas, incluidos cuatro perfiles donde G falla.
- `virtual_d_hip.py azar 1 20000` generó 20.000 perfiles numéricos.
  Los 14.894 que satisfacían ambas hipótesis terminaron correctamente.
  Hubo 205 fallos fuera de esas hipótesis. La generación no exige incidencia geométrica.
- Para D′, un revisor independiente controló 329.381 perfiles relajados.
  También reconstruyó 257 ideales y contó el vector mediante complementos.
  Otro revisor materializó 128 ideales con 128.273 monomios.
- Para D original, otro control sobre 1.960 espacios examinó 1.306 salidas críticas.
  Estos ensayos complementan la enumeración exhaustiva de la sección 5.5.
- Los controles ponderados reconstruyen ideales y comparan sus cantidades por grado.
  Los programas, semillas, incidencias, resultados y dictámenes independientes acompañan este informe.

Los experimentos sobre espacios concretos no prueban afirmaciones universales.
El teorema B depende del certificado finito y su reducción matemática.
Los teoremas A y C tienen demostraciones independientes de los ensayos.
Toda la elaboración y revisión fue realizada por instancias de IA.
