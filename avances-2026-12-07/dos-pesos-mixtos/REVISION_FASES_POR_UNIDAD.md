# Revisión independiente de las transferencias de fase

31 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
Revisión de una prueba candidata. Ningún humano revisó este texto.
No hay prueba general.

## Alcance

Revisé [Fases por unidad](FASES_POR_UNIDAD.md), las dos operaciones
de IAL e IFC, la aplicación local de RPDG3, la disposición de las
listas y el cierre por anchos. Tomé como antecedentes el criterio
de Marcas y la expresión del objetivo por listas.
El control se escribió sin consultar programas ni registros del autor.

En una segunda lectura de la versión ampliada de FPUX1 revisé por
separado las dos hipótesis. La corrección del caso $2+1$ y la precisión
sobre destinos externos en el contacto derecho quedaron incorporadas.
No encontré una objeción matemática pendiente en los pasos revisados.

## Contactos y cuenta local

Escribamos $B=Y+((r-Y)\bmod c)$, con $0<r<c$.
En ambas piezas la cima derecha es $B=mc+r$.
A la izquierda las alturas añadidas son $jc-r$, con $j=1$ en IAL
y $j=2$ en IFC. Las contribuciones respectivas son
$$
              [X](j[c]-[r]),\qquad [Y](m[c]+[r]).
$$
En efecto, en la parte izquierda el tramo de $c-r$ filas usa una
marca situada $r$ pasos más allá del corte y aporta
$[X]z^r[c-r]$. IFC agrega un rectángulo superior.
Las marcas alcanzables desde la derecha son independientes de $X$.
Restar las dos referencias da exactamente
$([Y]-[X])([r]-r[c]/c)$.

Si sigue una columna ordinaria de ancho $Z$ con primera marca positiva
a altura $h$, la condición precisa es $B\le Z+h$.
La esquina derecha del par tiene suma $Y+B$ y ninguna marca del par
la supera. La primera ordinaria externa tiene suma $Y+Z+h$.
Una marca ordinaria alcanzable más a la derecha requiere otro ancho
mayor que $c$. Si falla la desigualdad, la celda $(Y,1)$ usa un
destino de suma estrictamente menor que su esquina. En las aplicaciones
a IFC la pareja es final.

Las marcas ordinarias previas a la pieza quedan por debajo de sus
filas en cada columna. En IAL la primera esquina posterior izquierda
tiene suma $mc+c>B$, de modo que no mejora la diagonal. En IFC la
suma de la esquina posterior izquierda supera a la de su esquina propia.
Desde la columna anterior a la pareja las abscisas de las marcas
nuevas cuestan al menos $X>c$ pasos desde el borde.
La separación vertical se mide desde la cima de cada operación completa,
incluidas las bases grandes de las listas.

Por ejemplo, con $c=10$, $(X,Y,Z)=(14,18,12)$ y $h=10$, el envío
$r=2$ da $B=22=Z+h$. Para $r=6$ se tendría $B=26$ y la edad de
$(18,1)$ bajaría de $25$ a $21$. Son ejemplos de igualdad permitida
y de una operación que debe excluirse.

## Fases y listas

La composición IFC seguida de IAL en la pareja final con último
ancho $p$ traslada las fases en $(-p,p)$. Recorre la fibra de suma
fija en la clase común módulo $D=\gcd(p,c)$.
En $X,p,p$, el envío $p\bmod c$ en la primera pareja tiene cima
derecha $p$, independiente de $X$ y de la tercera fase.
Si $D=c$, los ajustes son vacíos.

Para $p$ máximo se puede ordenar el sufijo sin la primera columna
de menor a mayor dejando al final las dos copias de $p$.
La hipótesis inductiva permite primero esta permutación y luego
fijar las dos fases siguientes en $a-D$, compensando en otra columna.
Con $Y\le Z$ se tiene $B<Y+c\le Z+c$. Tras fijar la primera fase,
se restaura el orden del sufijo y se usan sus ajustes para las demás.
En el mismo tamaño ya se pueden alinear todas las columnas salvo la
última. Esto permite permutar el prefijo por RPDG3. La penúltima
columna de ancho $p$ se mantiene alineada y protege el extremo de
cada banda, de altura a lo sumo $p+c$. Al cambiar de orden entre
dos bandas se aplican las desigualdades de entrada y salida de RPDG3.
Este razonamiento usa solo la hipótesis para sufijos más cortos.

En la disposición de una lista, la última especial tiene incremento
cero. Las tres especiales contienen una, dos o tres entradas nulas,
según la partición sea $3$, $2+1$ o $1+1+1$. Al retirar la última
especial quedan respectivamente $(2p,p)$, $(p,0)$ o $(0,0)$ en
orden decreciente. La caída al entrar en esa pareja es a lo sumo
$p$. Dentro de cada grupo de índices no especiales, la caída es el
ancho siguiente. Entre grupos no hay caída. El desnivel posible al
salir de la primera columna es menor que $c$. La comparación de
esquinas es válida incluso si se omiten rectángulos de altura cero.

## Caso de un intervalo común

Si todos los anchos están en $(kc,(k+1)c]$ con máximo común divisor
$D$ respecto de $c$, se puede omitir el ordenamiento previo del
sufijo. Al transferir $D$ se tiene $B\le (k+1)c+D\le Z+c$.
Cada rotación del prefijo tiene altura a lo sumo $(k+1)c$.
La penúltima columna alineada la protege pues $p+c>(k+1)c$.
Si $D=c$, las fases ya coinciden y se omiten las transferencias.

En una pareja final $p,x$ inicialmente alineada, sea $q=c/D$.
Las $q$ repeticiones de IFC seguida de IAL transfieren los residuos
$-(2j+1)x$ y $(2j+2)x$ para $0\le j<q$. Cada monto no nulo aparece
exactamente dos veces. Al dividir por $D$, el factor $x/D$ es una
unidad módulo $q$. Si $q$ es impar, cada una de las dos progresiones
recorre todos los residuos. Si es par, una recorre dos veces los
pares y la otra dos veces los impares. Tras las $q$ repeticiones se
recuperan las fases originales. Por tanto se puede añadir a cada
registro de $x$ la misma cantidad par antes de los envíos desde $x$.

## Compensación con $p$ máximo

Los enteros $n_{x,r}$ se agregan por ancho. Así, reasignar índices
de igual peso conserva el registro. Para cada ancho, la suma de
alturas finales menos las capas iniciales y las listas deja $Rc$
por copia en promedio. En las rotaciones cada ancho atraviesa la
misma altura de banda, múltiplo de $c$. De aquí se sigue
$\sum_r r n_{x,r}\equiv0\pmod c$. Además $\sum_x n_{x,r}=0$
por cada monto. Basta por tanto compensar los anchos distintos de $p$.

Supongamos $D<c$, pongamos $q=c/D$ y $t=p\bmod c$.
En $p,x,p,p$ todas las fases se leen respecto del nivel inicial.
Para cada monto $r$ elegimos $0<j<q$ con $jt\equiv r\pmod c$.
Se llega a la segunda fase $-r$ mediante $j$ envíos de $t$ desde
$x$ a $p$. El ajuste interno de las dos últimas permite seguir
la secuencia
$$
 (0,-r,-r,2r)\longrightarrow(-r,0,-r,2r)
 \longrightarrow(-r,0,0,r)\longrightarrow(0,-r,0,r).
$$
Los pasos primero y último usan IAL en la primera pareja con montos
$r,c-r$. En ambos se tiene $h=c$ y $B<x+c\le p+c$.
La secuencia se puede repetir ajustando solo las dos últimas fases
entre repeticiones. Luego $q-j$ envíos de $t$ desde $x$ y un ajuste
interno devuelven la alineación.

Recorriendo los $q-1$ montos y repitiendo cada pareja $l$ veces,
el registro en $x$ pasa a
$$
                  n_{x,r}+2l-q(q-1)\mathbf1_{r=t}.
$$
Si $r=c/2$ ambos envíos del mismo paso cuentan y se conserva el
factor dos. Un mismo $l$ grande hace no negativas todas las entradas.
La suma ponderada sigue siendo cero módulo $c$. Por tanto los envíos
desde $x$ en $x,p,p,p$ cancelan el registro y permiten realinear.

Para $c=10$, $p=34$ y $x=20$, el máximo común divisor de $x$ y $c$
es $10$, mientras que $D=2$. En el orden $2,4,6,8$ tomamos el
registro de prueba $(-3,1,1,2)$. Con $l=10$ se obtiene
$(17,1,21,22)$, de suma ponderada $340$. El programa comprueba cada
paso hasta volver a las fases iniciales y al registro nulo.

## Reserva y terminación

Las elecciones de fases y permutaciones pueden hacerse antes de
escoger la altura de la reserva. Los residuos de las bases de listas
tienen un número finito de valores, y la cantidad de listas se acota
por el número de parejas exteriores. Los procedimientos de ajuste
de fases usan la inducción sobre sufijos y a lo sumo $q$ repeticiones
por fase fijada. De aquí resulta una cota para los registros que hay
que cancelar y, por las fórmulas anteriores, para las repeticiones
de la compensación.

La altura adicional requerida al alinear columnas queda acotada si
se mide desde el máximo previo. En cada lista, el sumando $d$ se usa
una sola vez en esa cota y aparece en todas las alturas finales.
Después de restar los centros simples iniciales y esos sumandos $d$,
basta por tanto un número de alturas $c$ que depende solo de $c$ y
de la lista de anchos. La compensación inicial termina a una altura
común que difiere en un múltiplo de $c$ de la anterior. Conviene
restaurar el orden inicial por RPDG3 antes de trasladar el plan.

## Controles reproducibles

El [programa](revision_fases_por_unidad/revision_fases_por_unidad.py)
se ejecuta en un solo proceso. El
[registro](revision_fases_por_unidad/revision_fases_por_unidad.log)
se reproduce desde el directorio de esta nota con Python 3.12.

~~~sh
cd revision_fases_por_unidad
python3 -B revision_fases_por_unidad.py | diff - revision_fases_por_unidad.log
~~~

* Se calcularon los destinos por búsqueda entre marcas dominantes en
  la pareja aislada y por sucesoras en tableros de cinco columnas.
  El barrido inicial cubrió 15 384 tableros y 53 742 861 celdas.
  Hubo 4 463 contactos inválidos previstos y 1 933 igualdades en la
  cota. Se verificaron además los cuatro ejemplos de contacto y
  48 tableros fuera del intervalo común, con 758 185 celdas en estos últimos.
* La búsqueda en los grafos dirigidos de sufijos de dos a cuatro
  columnas verificó conectividad fuerte en 1 614 grafos con 627 690
  estados para módulos reducidos de dos a nueve.
* Para la primera condición se controlaron 2 016 recorridos de la
  pareja final con 126 348 operaciones. Para la segunda se verificaron
  240 compensaciones con 13 360 322 operaciones de fase.
* Se comprobaron 160 bandas de rotación con 191 471 celdas.
* Se verificó el orden de las esquinas en 10 574 listas, usando
  todas las particiones de cuatro a ocho índices para dos elecciones
  de anchos por tamaño.

Los controles locales y de fases no construyen matroides completos.
No aparecieron discrepancias imprevistas.
