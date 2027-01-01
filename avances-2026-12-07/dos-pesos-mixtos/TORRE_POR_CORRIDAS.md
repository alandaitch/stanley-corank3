# Torres por corridas y mesetas en dos extremos

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado

Mantenemos las hipótesis y símbolos de [Dos prefijos](PREFIJOS_DOBLES.md), §1.
En particular $p$ tiene un rayo máximo $A$ entre ambos centros.
Las listas $P,S$ excluyen respectivamente ese rayo y el común.
Las secundarias de $Q$ son todas sus rectas excepto una máxima $L_0$.
Ponga para cada lista $F$ y cada $j\ge2$
$$
 c_j(F)=\#\{h\in F:h>j\},\qquad U_j(F)=\sum_{h\in F}(h-j)^+ .
$$
Ponga además
$$
         D_i=R_i-U_{i+1}(P),\qquad X_j=R_{j-1}-U_j(S).
$$
Estas diferencias son las demandas de las secundarias tras quitar los rayos correspondientes.
La primera coincide con $D_i$ de [Cuartetos tardíos](CUARTETOS_TARDIOS.md).
En particular ambas sucesiones son no crecientes y no negativas.

**Teorema candidato a mano.**
Vale Stanley para el dual de la expansión bajo las dos condiciones siguientes.

- Si $c_{i+1}(P)>0$ e $i\ge1$, se tiene $D_i\ge k$.
- Si $c_j(S)>0$ y $R_{j-1}<k$, se tiene
$$
              X_j\ge j\min\left(c_j(S)-1,
                          \left\lceil\frac{X_{j+1}}{j+1}\right\rceil\right).
                                                                       \tag{1}
$$
Así basta que $D_s\ge k$ para $s=\max(P\cup S)-2>0$.
Para $s\le0$ no hay condiciones.

Esto refuerza el teorema de Dos prefijos.
Para una lista con $c_j>0$, el instante usado allí es
$\min(k,U_j+j(c_j-1))$.
En el lado de $P$ es al menos $U_j$ porque $U_j(P)\le k$.
En efecto, si $A=K$, los rayos de $P$ suman $k$.
Si $A<K$, hay al menos $K-1$ rayos en $P$ al considerar $L_0$.
Entonces $U_j(P)\le n-A-(K-1)\le k$.
En el lado de $S$, la condición anterior exige $X_j\ge j(c_j-1)$ cuando $R_{j-1}<k$.

## 2. Un algoritmo para una pared

Trabaje con peso común uno.
La cadena puesta en un extremo tiene etiquetas $\gamma_1,\gamma_2,\ldots$.
Se completan con ceros.
Ponga $T_j=\gamma_{j-1}$ para $j\ge2$.
En los pisos del uno al $T_j$, la parte extrema mide al menos $j$.
En las posiciones $T_{j+1}<a\le T_j$ mide exactamente $j$.
Esto se usa únicamente para $j\ge2$.

La torre de la pared usa para cada $h\in F$ los valores $h-1,\ldots,0$.
El largo total es al menos $k$.
Ordenaremos esos valores admitiendo esquinas defectuosas, como en [Cuartetos H](CUARTETOS_H.md).
Para el valor $j$ disponemos de $c_j$ fichas.
Hay $U_j$ fichas de valor al menos $j$.
Llamemos corrida completa desde $j$ a la lista $j,j-1,\ldots,0$.

Trate $j=\max F-1,\ldots,2$ en orden descendente.
Sea $d'$ la cantidad de corridas completas ya escritas.
Cada una usó una ficha de cada valor de cero a $j$.
El largo escrito es
$$
                          U_{j+1}+(j+1)d'.                              \tag{2}
$$
En efecto, todas las fichas de valores superiores ya están escritas.
Las únicas fichas menores o iguales a $j$ pertenecen a corridas completas.
Como $d'\le c_{j+1}\le c_j$, elija un entero $d''$ con $d'\le d''\le c_j$.
Escriba $d''-d'$ corridas completas desde $j$.
Luego escriba seguidas las $c_j-d''$ fichas restantes de valor $j$.
Para el siguiente valor tome $d'=d''$.
Termine con las corridas $1,0$ disponibles y luego los ceros restantes.

Ningún descenso supera uno.
Una tanda al final de una etapa necesita continuar con el valor inferior.
Esa ficha existe porque entonces $d''<c_j\le c_{j-1}$.
Aquí $c_1$ cuenta los rayos de tamaño mayor que uno.
Las únicas esquinas defectuosas son repeticiones positivas dentro de las tandas.
El último valor escrito es cero.

Usaremos dos elecciones de $d''$.

- **Descensos completos.** Si $T_j\ge\min(k,U_j+j(c_j-1))$, tome $d''=c_j$.
- **Ajuste.** En otro caso tome
$$
 d''=\min\left(c_j,\max\left(d',
                 \left\lceil\frac{T_{j+1}-U_{j+1}}{j+1}\right\rceil\right)\right).
                                                                       \tag{3}
$$
Por (2), toda repetición de $j$ en el ajuste empieza después de $T_{j+1}$.
Para comprobar que termina a tiempo, observe que la última ficha $j$ aparece en
$$
                          U_j+j\min(c_j-1,d'').                         \tag{4}
$$
Si hay tanda, basta contar las $j$ fichas menores por cada corrida completa.
Sin tanda, el último $j$ encabeza la última corrida que pasó por $j$.
No hay fichas menores fuera de las corridas en esta etapa.
Esto da (4), incluso si todas las corridas empezaron más arriba.
En este último caso $d'=d''=c_j$ y $c_{j+1}=c_j$.
Después de la última corrida no quedan fichas de valores mayores que $j$.

En descensos completos no hay repeticiones positivas de $j$.
Si $T_j=k$ no importa que las corridas terminen después del piso $k$.
Si $T_j<k$ exigimos que (4) no supere $T_j$.
Entonces la proyección queda cubierta para ese valor.
Además, toda esquina defectuosa coincide con la parte extrema.
Son exactamente las condiciones usadas en [Rayos](../../avances-2026-11-29/rayos/RESULTADO.md), Teorema 17.

**Precisión.**
En las aplicaciones haremos el ajuste también cuando los descensos completos sean posibles.
Solo pasaremos forzosamente a descensos completos en una cola final de etapas.
Esto evita transmitir demasiadas corridas completas a una etapa posterior más exigente.

## 3. El extremo de $q$

Use $F=S$ y las cadenas concretas de Dos prefijos, §2.
Si $s=0$ no hace falta el argumento.
En la primera cadena se tiene
$$
        T_j=\min(k,R_{j-1})\quad (2\le j\le s+1),\qquad
        T_{s+2}\le R_{s+1}.
$$
Haga el ajuste mientras $T_j<k$.
Después use descensos completos.
Esto es una cola de etapas porque $T_j$ no decrece al disminuir $j$.

Antes de esa cola, el valor actualizado por (3) cumple
$$
                   d''\le\left\lceil\frac{X_{j+1}}{j+1}\right\rceil .
$$
En efecto, $T_{j+1}-U_{j+1}(S)\le X_{j+1}$.
En todas las etapas previas se usaron numeradores acotados por $X_{j+1}$ y denominadores mayores.
La hipótesis (1) da entonces la cota requerida en (4), pues $T_j=U_j(S)+X_j$.

## 4. El extremo de $p$

Use $F=P$ y ponga $B=\max P$.
Si $B\le2$, bastan corridas completas.
Suponga $B\ge3$.
En el nivel $i=j-1$ con $2\le j\le B-1$ se tiene
$$
       R_i=k+U_j(P)+Y_j,\qquad Y_j=D_{j-1}-k\ge0 .
$$
En particular la primera cadena pagó $k$ en $i$.
Sea $w=K-s-2$.
La segunda cadena paga al menos
$$
                 \min(R_i-k,k-(i-w)^+).
$$
Si $T_j\ge k-(i-w)^+$, se permiten descensos completos en esta etapa.
En efecto,
$$
  \min(k,U_j(P)+j(c_j(P)-1))\le\min(k,n-A-j)\le k-(i-w)^+.
$$
La primera desigualdad usa que $P$ suma $n-A$.

Estos niveles forman una cola de etapas.
Para verlo, recuerde $r=\max(\{0\}\cup\{i\le s:R_i\ge2k-i\})$.
En $i>r$ hasta $s$, si queda demanda, $R_i-k<k-i$.
En $i<r$ se toma $f_i\ge k-(i-w)^+$.
Solo $i=r$ puede necesitar cualquiera de las dos opciones.
Haga descensos completos en la cola y ajuste en las otras etapas.
En cada ajuste
$$
                         T_j=R_i-k=U_j(P)+Y_j .
$$

**Suficiente espacio para cada ajuste.**
Si $T_{j+1}=0$ no se ha necesitado ninguna corrida completa ni se necesita ahora.
Suponga $T_{j+1}>0$.
Para todo $\ell\ge j+1$ con $T_\ell>0$, la primera cadena pagó en $\ell-1$
$$
                \lambda_{\ell-1}=k-\delta,\qquad 0\le\delta\le\ell-1 .
$$
Si $\ell\le B-1$ entonces $\delta=0$.
Para estimar $d''$ en (3) solo cuentan las etapas ya tratadas y la actual.
Por ello basta considerar $j+1\le\ell\le B$.
La única corrección posible es $\ell=B$.
En todo caso
$$
                T_\ell-U_\ell(P)\le D_{\ell-1}-k+\delta .
$$

Escriba $i'=\ell-1$.
Si $\ell<B$, entonces $D_{i'}\ge k$ por hipótesis.
Si $\ell=B$, entonces $U_\ell(P)=0$ y $D_{i'}>k-\delta\ge k-i'$.
Llame $v$ al número de secundarias de tamaño al menos $i'+2$ fuera de $P$.
La desigualdad de incidencias de D′ se aplica al subconjunto de esas rectas.
En efecto, cada una tiene al menos $|L|-1$ puntos fuera de $L_0$.
Las repeticiones suman a lo sumo una por pareja de rectas.
Por tanto
$$
                   D_{i'}-k\le\binom v2-i'v .
$$
En ambos casos debe ser $v\ge2i'+1$.
Para $1\le v\le2i'$ el lado derecho no supera $-i'$.
Por monotonía de las cantidades de rectas y $j-1<i'$,
$$
                  D_{j-1}-D_{i'}\ge v\ge2i'+1 .
$$
Luego
$$
         T_\ell-U_\ell(P)\le Y_j-(2i'+1)+\delta\le Y_j-j .
$$
Si esta diferencia es positiva, escriba $a=T_\ell-U_\ell(P)$.
Se tiene
$$
             j\left\lceil a/\ell\right\rceil\le a+j-1\le Y_j .
$$
Toda actualización anterior y la actual quedan acotadas por $\lfloor Y_j/j\rfloor$.
Así $jd''\le Y_j$ y (4) no supera $T_j$.

Ambas paredes cumplen proyección y cobertura de maximales deficientes.
El pegado, incluidas las columnas vacías si $d=0$, es el de Dos prefijos, §5.
La dilatación por el peso común da el resultado. $\square$

## 5. Separación

En un plano proyectivo de orden $m\ge5$, distinga dos puntos $p,q$.
Elimine tres puntos distintos de la recta común, preservando ambos centros.
Los demás puntos ordinarios forman $Q$.
Entonces
$$
          n=m^2+m-4,\qquad k=m^2-5,\qquad A=m,\qquad s=m-2.
$$
La recta común retiene $m-4$ puntos ordinarios.
Las otras $2m$ rectas por los centros retienen $m$ cada una.
Entre las rectas que evitan ambos centros, $3m$ retienen $m$ puntos.
Las otras $m^2-4m$ retienen $m+1$ puntos.
Hay al menos dos de estas últimas.
Se obtiene
$$
             R_s=2(m^2-4m-1)+5m=2m^2-3m-2,
 \qquad D_s=R_s-(m-1)=2m^2-4m-1\ge k.
$$
En cambio, $C_s(P)=(m-1)^2>R_s-k=m^2-3m+3$.
Por simetría tampoco sirve la otra orientación de Dos prefijos.
Aquí $D_{s+1}=m^2-4m-1<k$, luego $b=s$ en Cuartetos tardíos.

**Límite.**
Si $D_i<k$ y $U_{i+1}(P)>0$, la primera condición falla.
En particular el ajuste no resuelve los dos centros en todo tamaño.

## 6. Control finito

El [programa](control_torre_por_corridas.py) importa el de [Dos prefijos](control_prefijos_dobles.py).
Usé Python 3 con aserciones.
El [registro](torre_por_corridas.log) es ilustrativo.
La prueba no usa estos datos.

Para $q$ formé listas $S$ de una a cuatro partes entre dos y siete.
Pedí alguna parte mayor que dos.
Como resto usé hasta tres partes entre tres y ocho.
Tomé todo $k$ desde uno hasta la masa de $S$.
No exigí geometrías subyacentes.
De 270480 casos, 213521 pasaron (1).
En 62342 de estos fallaba la condición anterior de descensos completos.

En el extremo de $p$ consideré los perfiles proyectivos de órdenes 5 a 31.
Quité de cero a $m-1$ puntos ordinarios del común.
Exigí al menos dos rectas intactas de tamaño $m+1$ y $D_s\ge k$.
Sobrevivieron 459 perfiles, sin exigir existencia de los planos.
En 378 de ellos la segunda cadena no alcanzaba para los descensos completos.

Además usé un perfil numérico con $K=6$, $k=14$ y $P=(4,4,4,1,1)$.
Tiene siete secundarias de tamaño seis, cinco de cuatro y cuarenta pares.
Las primeras cadenas son $(14,14,13,7)$ y $(14,12,1)$.
Esto comprueba el caso con corrección positiva al comenzar el ajuste en $B-1$.

Comprobé las multiplicidades, los descensos, la fórmula (4) y las dos condiciones de pared.
