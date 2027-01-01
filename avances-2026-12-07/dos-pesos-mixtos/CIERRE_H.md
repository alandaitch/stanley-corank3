# Cierre de H por desigualdades enteras

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

## 1. Alcance y notación

**Enunciado.** Sea $N$ simple de rango tres con un punto distinguido $p$. Damos a $p$ un peso entero positivo arbitrario. Damos a todos los demás puntos un peso entero positivo común. Para el dual de la expansión, el vector $h$ es una O-sucesión pura.

La prueba usa una comprobación finita de desigualdades en [cierre_h.cpp](cierre_h.cpp). En las §§2 a 5 se prueban las cotas. La §6 identifica lo comprobado por programa. Solo se aborda H. Quedan fuera los pesos arbitrarios en varios puntos.

Usamos [UMBRAL_H](UMBRAL_H.md) y sus dos tableros. Suponemos un fallo de H. En $Q=N-p$ los rayos tienen tamaños $A=g_1\ge B=g_2\ge C=g_3\ge\cdots$. Hay $e$ rectas exteriores. Sus dos mayores tamaños son $H\ge H_2\ge B+2$. Sean $K\ge M\ge L$ los números $A,H,H_2$ ordenados. Ponemos
$$
 J=M-2,\qquad x=K-M,\qquad y=M-L,\qquad e_0=J(J+1)+2.
$$
Por UMBRAL_H tenemos $4\le B\le J<2025$ y $e_0+Jx\le e<3J^2$. El primer tablero tiene $J$ niveles. El otro usa como final el cuarto rayo. Tiene $h=H_2-2$ niveles, con $B\le h\le J$. Los prefijos regulares de la primera ronda tienen longitudes $b$ y $b_4$ respectivamente. Vale
$$
 1\le b_4\le b\le B-3,\qquad C\ge b+3.
$$
Si algún prefijo es vacío ya hay solución. Las cotas siguientes sirven en ambos tableros.

## 2. Contar las rondas según la longitud de su prefijo

En un tablero escribimos $k$ para la longitud máxima, $a$ para el prefijo inicial y $D_i$ para las demandas iniciales. Las primeras filas hasta el último nivel inclusive miden $k$, contando desde cero. Cada diferencia $\beta_i=D_i-D_{i+1}$ cuenta rectas activas de la lista de demandas. En particular $\beta_i\le e$.

Seguimos [la prueba de vida](REVISION_CREDITO_VIDA.md) y [la del flujo](REVISION_CREDITO_FLUJO.md). El prefijo de una ronda termina en $q$. Las ofertas regulares se llaman $u_i$. Contamos hasta un primer fallo. Por ahora basta que los créditos sean admisibles.

Para $1\le t\le a$ sea $c_t$ el número de rondas con $1\le q\le t$ y $u_1<k$. Forman un tramo final de las rondas regulares. En efecto, $q$ no aumenta. Cuando $u_1<k$ se retira una fila de largo menor que $k$ junto con todas las mayores. En particular el número de rondas con $f_0>f_1$ entre las regulares es a lo sumo $c_a$.

Para una cota entera $E\ge e$ definimos en orden creciente
$$
 K_t=1+\max\left\{l\ge0\text{ entero}: l^2+\sum_{j=1}^{t-1}\binom{(l-K_j)^++1}{2}< tE\right\}. \tag{1}
$$
Aquí $K_t$ es solo un contador. No es un tamaño de recta.

**Lema.** Se tiene $c_t\le K_t$ para todo $t$ y $c_a\le K_a-1$.

*Prueba.* Para $t<a$ suponemos $c_t>0$. Al comenzar la primera ronda contada, si el nivel $t+1$ sigue activo, su demanda restante es menor que $f_{t+1}\le f_q\le u_1$. Si salió antes, su resto es cero. En cada ronda se pagó al nivel uno al menos lo pagado a ese nivel. Así la diferencia entre ambos restos es a lo sumo $D_1-D_{t+1}\le te$. Después de este pago del nivel uno queda menos de $te$. Tomamos $l=c_t-1$ rondas finales.

Para $t=a$ el primer pago fue $k$ y $D_{a+1}<k$, con demanda cero si no hay nivel siguiente. Por ello $D_1-k<ae$. Tomamos $l=c_a$ rondas finales.

En cualquiera de esos tramos, si quedan $m$ filas al comenzar una ronda, el pago del nivel uno es al menos $m-1$ por (1) de la prueba de vida. Contar dos filas por ronda da al menos $l^2$ en total. Además, por cada $j<t$, las rondas con $q>j$ retiran una fila adicional de índice $j+1$. Hay al menos $(l-c_j)^+$ de tales rondas. Cada fila adicional se cuenta al comienzo de todas las rondas del tramo hasta el momento de retirarla, inclusive. El menor total para $r$ de esas filas se obtiene en las primeras $r$ rondas y es $\binom{r+1}2$. Por inducción $c_j\le K_j$ para $j<t$. Se obtiene la desigualdad de (1). Esto prueba las dos cotas. $\square$

## 3. Un crédito común

Al terminar la primera ronda damos a todos los niveles $i\ge2$ sobrevivientes el crédito
$$
 d=\lfloor4a/5\rfloor+1.
$$
Todas las ofertas iniciales del prefijo fueron $k$. No disminuyeron ninguna diferencia interna. Además $v=\beta_i\ge\beta_a\ge 2a+1$ para $i\le a$, pues $0\le D_a-k\le\binom{\beta_a}2-a\beta_a$ y $\beta_a>0$.

Antes de cualquier ronda con el nivel $i\ge2$ positivo, la cantidad $c$ de pagos anteriores menores que $k$ en ese nivel cumple, por la prueba de vida,
$$
 c+(i+1)\binom c2 < D_i-k\le\binom v2-iv
$$
si ya hubo primera ronda. Resulta $c<3(v-1)/5$. En ese argumento real, el lado izquierdo para $i=2$ supera a $\binom v2-2v$ en $(v^2+28v+21)/25$. Desde allí es creciente y aumentar $i$ favorece la desigualdad. Por eso
$$
 \beta_{i-1}-1-c\ge v-1-c>2(v-1)/5\ge 4a/5.
$$
Queda justificado $d$ por la misma inducción de vida. En la diferencia adyacente se pierde una unidad por pago menor que $k$ y además el crédito gastado.

Sea $u=B-1$. En ambos tableros hay a lo sumo $u$ huecos cobrables en fronteras regulares, por UMBRAL_H. La cota convexa de flujo concentra esos huecos en una sola frontera $s\le a$. Para $s=1$ cuesta $u$. Para $s\ge2$ cuesta
$$
 \sum_{j=1}^{s-1}(u-jd)^+ + (u-(s-1)d)^+ .
$$
Mientras los términos no se truncan, pasar de $s$ a $s+1$ cambia el costo en $u-(s+1)d$, incluso desde $s=1$. Al truncarse el último término ya no puede haber aumento. Así basta
$$
 P(a,u)=ru-d\left(\binom r2+r-1\right),\qquad
 r=\max(1,\min(a,\lfloor u/d\rfloor)).
$$
En adelante escribimos
$$
 g(t,h)=th-\binom{t+1}2,\qquad
 R(b,h,u,E)=\max_{1\le t\le b}\{K_t-1+P(t,u)+g(t,h)\}.
$$
Según [SALIDAS_H, §3](SALIDAS_H.md), $g(t,h)$ cubre los cargos entre reservas para $h$ niveles y prefijo $t$. Entonces $R$ paga esos cargos y las pérdidas regulares. En $R$ usamos (1) con $E$. Estas cotas son crecientes en sentido amplio en $u$ y $E$, como se ve por la maximización y por inducción en (1).

Un fallo exige que el margen sea **estrictamente menor** que $R$ más los costos restantes de salidas y filas libres. En los tableros de UMBRAL_H el margen es al menos $e-1$. Por integridad, en caso de fallo $e$ es a lo sumo esa suma.

## 4. Cotas para el tramo corto

### 4.1. Contar también las rectas por la intersección

Ponemos $S=(J+1)^2$ y llamamos $w$ a la cantidad de rayos de tamaño al menos dos.

- Si $A\ge M$, los tamaños $K,M$ corresponden a un rayo y una exterior. Vale $e\ge (K-1)(M-1)+B=S+B+(J+1)x$. Si se cortan en $v$, contamos las $(K-1)(M-1)$ secantes que evitan $v$, la exterior y las rectas de $v$ hacia el segundo rayo fuera de la exterior. Estas últimas son distintas y hay al menos $B-1$. Si son disjuntas ya hay $KM$ secantes exteriores.
- Si $A<M$, los dos tamaños corresponden a exteriores. Se tiene
$$
 e\ge S+B+(J+1)(x-1),\qquad e+w-2\ge S+B-2+(J+1)x. \tag{2}
$$
En efecto, si se cortan en $v$, de las $(K-1)(M-1)$ secantes fuera de $v$ a lo sumo $\min(w,M-1)$ son rayos. Sumamos las dos exteriores y las rectas de $v$ hacia un rayo distinto del suyo de tamaño al menos $B$. Quedan al menos $B-2$ al evitar las dos exteriores. Si son disjuntas hay $KM$ secantes, a lo sumo $\min(w,M)$ rayos, además de ambas exteriores. También alcanza.

### 4.2. Usar el índice que impide el pegado

Por el argumento de UMBRAL_H, §2, hay un índice $i>b$ que impide el pegado del primer tablero. Hay al menos dos rayos de tamaños $\ge i+2$ entre los distintos del primero. Distinguimos dos casos y definimos $D$ y $c$ como sigue.

- Si son exactamente dos, por los Corolarios 18 o 19 de [RY](../../avances-2026-11-29/rayos/RESULTADO.md) se tiene $D_i\le i$ en el primer tablero. Las dos entradas de tamaños $M,L$ dan $D_i\ge2J+2-y-2i$. Usamos $D=1$ y $c=\max(b+3,2+\lceil(2J+2-y)/3\rceil)$. Así $C\ge c$.
- Si son al menos tres, usamos $D=2$ y $c=b+3$. Tenemos $C\ge g_4\ge c$.

Sean $u=B-1$ y $E\ge e$. Por la separación de huecos de [SALIDAS_H, §4](SALIDAS_H.md) y la de los pedidos de [UMBRAL_H, §3](UMBRAL_H.md), un fallo del primer tablero exige $e\le F_1$, donde
$$
 F_1= R(b,J,u,E)+\sum_{j=0}^{J-1}
 \left(B-c+1+\min(c-2,\lfloor j/D\rfloor,Y_j)\right),
 \qquad
 Y_j=\begin{cases}y&j<J-b,\\J&j\ge J-b.\end{cases} \tag{3}
$$
En efecto, si $D=2$ quedan dos rayos de tamaño al menos $c$ además del de tamaño $B$. Tras los primeros $B-c$ huecos las separaciones miden al menos tres. Si $D=1$ basta separación dos. Los primeros $J-b$ pedidos se acotan también por $B-C+1+y$.

Para el cuarto tablero definimos
$$
 Z(A,B,c,j)=\min\left(A-1,A-B+1+j,A-B+1+\lfloor(j+B-c)/2\rfloor\right).
$$
Por SALIDAS_H, (5), un fallo requiere $e\le F_4$, con
$$
 F_4=R(b,h,u,E)+\sum_{j=0}^{h-1}Z(A,B,c,j). \tag{4}
$$

### 4.3. Mover la fila duplicada

Si $B<A<M$, usamos también el cuarto tablero de [EXTERIOR_H](EXTERIOR_H.md) con una modificación. Para las dos filas de pago $z_2$ usamos las longitudes $z_2$ y $z_2+1$ en lugar de $z_2$ y $z_1$. Tenemos $z_2>0$ y $z_2+1\le z_1\le k$. La cadena, la torre y el pegado no cambian. La pérdida inicial vale uno. El margen pasa a $e+w-2$.

El prefijo inicial no cambia. Siguen valiendo las cuentas de vida y de filas libres, pues hay tantos huecos como antes y quedan las mismas filas superiores necesarias. Los $A-B$ huecos inferiores se conservan. Queda por acotar los intervalos con a lo sumo $j$ longitudes no huecas.

Si el intervalo no contiene $z_2+1$, sirve la cota anterior con el verdadero $C$. Si lo contiene y hay $r\ge2$ huecos en él, son $z_2+1,z_2,\ldots,z_r$. Si $r\le B-1$, entonces
$$
 j\ge(r-2)+\min(r-2,C-3)\ge 2(r-2)-(B-C).
$$
También $j\ge r-2$. Como $A-B\ge1$, alcanza $Z(A,B,C,j)$. Si $r>B-1$, entonces $j\ge B+C-6$. Para $j\ge B+C-4$ la cota anterior ya permite $A-1$. En los dos índices intermedios permite al menos $A-2$. Así en la suma total basta agregar dos, incluso al sustituir $C$ por la cota inferior $c$. Por (2) el fallo exige
$$
 S+B-2\le e+w-2<F_4+2. \tag{5}
$$

## 5. Cota para el tramo largo

Usamos
$$
 U=R(b,J,J-1,E)-g(b,J),\qquad
 G_0=\binom{J-b}2-\binom{(J-2b-1)^+}2.
$$
Se trata de repetir la suma de [UMBRAL_H, §§3 a 5](UMBRAL_H.md) con $U$ nuevo. Detallamos la diferencia porque $b_4$ podría ser menor que $b$.

Para el primer tablero, por (3) de UMBRAL_H, con la convención entera de §3,
$$
 e\le U+Ju+g(b,J)-\binom{b+2}2-G_y,
 \qquad G_y\ge G_0-Jy,\qquad u=B-1.
$$
Para el cuarto, por la cota lineal de su §4,
$$
 e\le U+g(b,J)+J(J+1+x)-J(u+b)/2+J(J-1)/4-Jy/2.
$$
En efecto, si $H_2=M$ tenemos $h=J$ y $A\le J+2+x-y$. Se ahorra incluso $Jy$. Si $H_2<M$ tenemos $h=J-y$ y $M\le A\le J+2+x$. Aumentamos $g(b_4,h)$ a $g(b_4,J)$ dentro de $R$. Al extender hasta $J-1$ la suma de $A-1-(u+b-j)/2$ se agregan $y$ términos de al menos $J/2$, pues $j\ge h\ge B$. Este ahorro no utiliza los cargos entre reservas.

Sumamos una vez la primera desigualdad y dos la segunda. Desaparece $u$. Usando $Jx\le e-e_0$ obtenemos
$$
 6e_0+2(e-e_0)\le 6U+6J^2+3J-6b-2-(J-2b)^2-2G_0. \tag{6}
$$

## 6. Comprobación y conclusión

**Comprobado por programa.** [cierre_h.cpp](cierre_h.cpp) descarta las siguientes condiciones necesarias. No recorre geometrías.

**Tramo corto, $4\le J<150$.** Escribimos
$$
 E_-=S+B+m(J+1)\le e<E_-+(J+1),\qquad
 E=S+(m+2)(J+1)-1.
$$
Se tiene $e\le E$. Por §4.1 y $e<3J^2$ basta $-1\le m\le2J$. Para cada $B,b$ en los rangos de §1 usamos $0\le y\le J-2$ y $D=1,2$. En efecto, $L\ge B\ge4$.

- Si $A\ge M$, entonces $m\ge x\ge0$ y $h=J-y$. En (4) se puede aumentar $A$ hasta $M+m$.
- Si $A<M$, entonces $y>0$, $A=M-y$ y $h=J$.

Se exige $A\ge B$, $h\ge B$, $c\le B$. Se descarta un caso si $F_1<E_-$ o $F_4<E_-$. También se lo descarta por (5) si corresponde. Para ahorrar operaciones se prueba primero la cota de (3) con todos los sumandos iguales a $B-1$. Las sumas de (3) se calculan agrupando valores iguales de $\lfloor j/D\rfloor$. Para (4) se usa $Z(A,B,c,j)=A-B+Z(B,B,c,j)$.

**Tramo largo, $150\le J<2025$.** Tomamos $m=0,1,3,7,\ldots$ con $e_0+mJ<3J^2$. Los intervalos
$$
 e_0+mJ\le e\le E=e_0+(2m+1)J-1
$$
cubren todo el rango. Para $1\le b\le J-3$ se comprueba que (6) es imposible incluso sustituyendo $e-e_0$ por $mJ$ a la izquierda.

**Aritmética.** Para (1) se usa búsqueda binaria. Los $K_t$ no decrecen. En efecto, $l=K_{t-1}-1$ sirve en el paso $t$ pues el sumando nuevo es cero. Luego en la búsqueda se cumple $l-K_j\ge-1$ para todo $j<t$. Con $s=\sum_{j<t}K_j$ y $ss=\sum_{j<t}K_j^2$, el doble del lado izquierdo de (1) es
$$
 2l^2+(t-1)l(l+1)-(2l+1)s+ss .
$$
Siempre $E<6J^2$, por lo que $128J$ es cota superior estricta para $l$ pues $t\le2024$. El cálculo usa enteros de 64 bits. Cada producto anterior tiene valor absoluto menor que $4\cdot2025\cdot(128\cdot2025+1)^2$ y la suma cabe holgadamente. Los tamaños y productos de índices calculados en 32 bits no superan $10\cdot2025^2$.

Para reproducir desde esta carpeta, con la cola de cómputo disponible en el entorno de trabajo, compilar con `c++ -std=c++17 -O3 cierre_h.cpp -o cierre_h` y ejecutar `./cierre_h` a través de la cola.

El programa terminó con código cero. La salida fue

```text
OK. Comparaciones finales en el tramo corto: 13529095. En el largo: 23738536.
```

**Conclusión del argumento asistido por computadora.** No queda ningún caso en los dos tramos. Un fallo contradice las cotas anteriores. Por UMBRAL_H y la dilatación de [ASINTOTICO](../h-salto/ASINTOTICO.md), queda H con los dos pesos indicados.

## 7. Intentos fallidos

- Si se omite la suma de (1), se pierde el efecto de las filas retiradas por las otras fronteras. Con $(J,m,B,b,y,D)=(10,0,10,7,0,1)$ y $A=M$, esa variante da $F_1=133$ y $F_4=132$ frente a $E_-=131$. No descarta el caso.
- Conservar la fila $z_1$ siempre pierde la contribución de $w$ en (2). Para $(J,m,B,b,y,D)=(10,-1,9,6,1,1)$ y $A=M-1$ se obtiene $F_1=120$, $F_4=121$ y $E_-=119$. La opción de §4.3 lo descarta porque $F_4+2=123\le128=S+B-2$.

Estas obstrucciones son numéricas. No se afirma que existan geometrías con esos parámetros.

## 8. Revisión

Se revisaron por separado [la reducción matemática](REVISION_CIERRE_H.md) y [el cálculo entero](REVISION_CIERRE_PROGRAMA.md). El [segundo verificador](control_cierre_h.cpp) usa diferencias finitas. Tras corregir el extremo del intervalo corto se volvieron a ejecutar ambos verificadores. Los dos terminaron sin casos pendientes. Los recuentos son de comparaciones y no de geometrías. Las revisiones son de otras instancias de Codex. Ningún humano revisó este texto.
