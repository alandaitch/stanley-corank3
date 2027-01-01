# Propagación de la proyección desde los dos lados

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. Ningún humano revisó este texto.
No hay prueba general.

## 1. Hipótesis y aplicación

Se usan las hipótesis del §1 de [Propagar una proyección](PROPAGAR_EN_RAYOS.md).
Un núcleo de masa $qD$ tiene un certificado puro con proyección en la escalera
$P(q,D)$ de $q$ partes iguales a $D$.
En coordenadas de anchuras esta escalera es la unión de los rectángulos
de lados $(iD,(q-i)D)$ para $1\le i<q$.
Se permite un núcleo colineal con certificado vacío.
Se insertan $q\ge2$ puntos de peso $C$ en una recta disjunta del núcleo.
Cada uno agrupa el núcleo en $q$ rayos de masa $D$.
Los pesos son enteros positivos y la geometría de rango tres está dada.

**Teorema candidato DMREX1.**
La unión admite un certificado puro con proyección en $P(q,D+C)$ si
$$
                   D\ge (\lceil q/2\rceil-2)C.                        \tag{1}
$$

**Corolario candidato DMREX2.**
En un plano proyectivo de orden $q$ conserve de dos a $q+1$ rectas por un
punto $o$ y suprima ese punto.
En cada rayo, formado por los $q$ puntos restantes de una de las rectas,
tome un peso entero positivo $a_i$, propio del rayo.
Si existe un orden de los rayos con
$$
           (\lceil q/2\rceil-2)a_i\le\sum_{k<i}a_k
                    \qquad (3\le i\le b),                             \tag{2}
$$
vale Stanley para el dual de la expansión y se obtiene la proyección en
$P(q,\sum_i a_i)$.
En particular, para $q\le8$ se admiten pesos arbitrarios por rayo.

En efecto, dos rayos se tratan con [Giro de dos rectas](GIRO_DOS_RECTAS.md),
§2, como en PRYX2.
Al insertar uno más, cada uno de sus puntos agrupa los anteriores en $q$
transversales, cada una con un punto de cada rayo previo.
Aplique DMREX1 en cada inserción.
Para $q\le8$ basta ordenar los pesos de mayor a menor.
No se exige representabilidad del plano.

## 2. Dos listas en una misma sección

Escriba $r=\lfloor q/2\rfloor$, $s=q-r$ y $S=D+C$.
Inserte los puntos por el tercer eje con espesor $C$.
Si ya hay $t$ puntos de la recta insertados, la masa previa es
$M=qD+tC$, con $0\le t<q$.
La fila cero es $P(q,D)$.
Para $1\le t<q$ forme dos listas de anchuras de esquinas.
Cada esquina $(x,y)$ tiene edad $M-x-y$.

En la lista izquierda use $j=1,\ldots,r$ en ese orden.
Ponga $u=\max(0,t+j-q)$.
Use siempre la esquina principal
$$
               (jD,\ (q-j)D+(t-u)C).                                \tag{3}
$$
Si $u>0$, inserte justo **antes** de ella la esquina
$$
               ((j-1)D+uC,\ (q-j+1)D+(t-u)C).                       \tag{4}
$$
Para la lista derecha aplique las mismas reglas hasta $s$ en lugar de $r$,
intercambie ambas coordenadas e invierta el orden de la lista.
Concatene primero la izquierda y después la derecha.

**Ajuste del último índice.**
En cada lado por separado, con longitud $k$ igual a $r$ o $s$,
si $D<(k-1)C$ trate su último índice $j=k$ como si $u=0$ en todas las filas.
Es decir, antes de la posible reflexión use solo la esquina fresca
$(kD,(q-k)D+tC)$ en esa posición.
Por (1) tenemos $(k-2)C\le D<(k-1)C$ y por tanto
$$
                          kD\le(k-1)S\le kD+C .
$$
Esa esquina cabe en el rectángulo del corte $(k-1)S$,
pues $M\le qS-C$. El ajuste requiere $k\ge2$.
En adelante $u$ siempre incorpora este ajuste.

**Posiciones y posibles igualdades.**
En (3) la edad vale $uC$, y en (4) es cero.
En un lado se tiene $u\le j-1$.
En los índices sin ajuste tenemos $(j-1)C\le D$,
pues, si se ajusta el último, en los demás se usa $j\le k-1$.
Así $(j-1)D+uC\le jD$.
Al pasar de la principal anterior a (4) la segunda coordenada disminuye
en $uC-(u-1)C=C$ y la primera aumenta en $uC$.
De (4) a (3) la segunda disminuye en $D$.
Entre dos principales sin intercalación el primer lado crece en $D$.
El segundo decrece en $D$ si la anterior tenía edad cero, y en $D-u_{j-1}C$
si la actual es la última ajustada y la anterior tenía edad positiva.
Si este descenso se anula, la anterior ya está contenida en su (4)
por tener edad $D$, como se detalla abajo.
Se entiende el extremo $(0,M)$ como principal inicial del lado izquierdo
y se usa el extremo reflejado a la derecha.

Entre las dos principales centrales las diferencias de coordenadas
son $(t-u_s)C$ y $(t-u_r)C$ en sus sentidos respectivos,
donde $u_i$ es el valor usado en la principal de índice $i$ de su lado.
Ambas son positivas pues $r,s<q$.

Si $uC=D$ las dos esquinas (4) y (3) tienen igual primera coordenada.
La principal queda contenida en (4). Se la suprime.
Análogamente a la derecha.
Después de esta supresión la lista es estricta, también si sigue
una última principal ajustada. En ese caso la segunda coordenada de (4)
es $D$ mayor que la suprimida.
Solo hay supresiones en la última fila y puede haber una en cada lado.

**Proyección.**
Salvo el último índice ajustado, ya verificado, en (3) se tiene $t-u\le q-j$, así que cabe en $(jS,(q-j)S)$.
En (4) se tiene $u\le j-1$ y $t-u=q-j$.
Cabe en $((j-1)S,(q-j+1)S)$ con $j\ge2$.
La simetría da la otra mitad.

## 3. Inclusión, serie y pureza

Cada principal sin ajuste crece en la segunda coordenada hasta alcanzar $(q-j)S$
en ella y después permanece fija.
La ajustada crece en todas las filas.
Una (4) siempre crece en la primera coordenada desde que aparece.
Esto también verifica el paso desde $t=0$, donde las dos principales
centrales se identifican.
La supresión por igualdad no modifica la unión de rectángulos.
Las filas crecen por inclusión, y la proyección del núcleo cabe en la primera.

Para dos esquinas sucesivas $(x,y),(x',y')$ el hueco vale $M-x-y'$,
incluyendo ambos extremos auxiliares.
Al pasar a (4) desde la principal anterior da $uC$.
Al pasar a (3) desde (4), o desde la principal anterior si $u=0$,
da $D$.
La otra lista tiene los mismos huecos por reflexión.
El hueco central entre las dos principales es $M-rD-sD=tC$.

Por tanto para $t\ge1$ hay $q$ huecos de masa $D$, un hueco de masa $tC$
y una copia de la edad de cada principal de edad positiva.
Al suprimir una principal con $uC=D$ se elimina su edad y un hueco $D$,
pues su abscisa coincide con la de (4) o, en el lado derecho, su ordenada.
No cambia el hueco central. En $t=0$ solo hay $q$ huecos de masa $D$.
El balance de huecos y edades se conserva.

Las partes reales de la contracción son las $q$ masas $D$
y, para $t>0$, la masa $tC$ de los puntos previos de la recta.
Cada edad positiva restante corresponde a una esquina idéntica de la fila anterior.
La fórmula de [Secciones impuras](SECCIONES_IMPURAS.md), §§2–3,
da la serie de cada contracción por cancelación de las edades con sus copias.
Hay esquinas de edad cero en todas las filas.
Las otras continúan desde la losa anterior y no producen maximales
en grado menor.
Con la inserción por el tercer eje, como en PRYX1, se obtienen la pureza y la serie
del dual por borrado y contracción. Esto prueba DMREX1. $\square$

## 4. Controles

El [programa](dos_mitades_de_rayos.py) parte del giro de dos rectas de PRYX2.
Comprueba el balance de huecos y edades, la inclusión de filas y las supresiones
en las dos mitades. En cada etapa reutiliza el verificador del numerador
y de la proyección de [PRYX](propagar_en_rayos.py).
El [registro](dos_mitades_de_rayos.log) cubre 104 cadenas para $2\le q\le14$,
con 728 inserciones de rayos y 542 360 sitios contados entre todos los sistemas.
De las inserciones, 229 exceden la cota de PRYX1 y 40 utilizan el ajuste del último índice.
Hubo 17 supresiones simples y 37 dobles.
Se verifican identidades numéricas sin suponer existencia de un plano
en cada orden ensayado.

El ejemplo con $q=13$ sí usa un plano sobre el cuerpo de trece elementos.
Los catorce pesos por rayo son $31,29,12,11,\ldots,1$.
En la primera inserción, $D=60=5C$.
Cada transversal elige el índice $ia+b$ en el rayo finito $i$
y el índice $a$ en el rayo del infinito.
Los dos parámetros recorren el cuerpo.
Hay 182 puntos y 183 rectas después de quitar el cruce.
La verificación por las rectas explícitas usa el [barrido de cajas](asignar_tres_rayos.py).
La serie tiene 1792 coeficientes y suma 867 919 104.
Se usan 2184 maximales. Los ensayos no intervienen en las pruebas.

~~~sh
python3 -B dos_mitades_de_rayos.py | diff - dos_mitades_de_rayos.log
python3 -B dos_mitades_de_rayos.py --ejemplo
~~~
