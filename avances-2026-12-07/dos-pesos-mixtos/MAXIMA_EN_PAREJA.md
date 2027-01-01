# La máxima ordinaria en las excepciones del caso B

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Enunciado

Usamos [el caso B](CASO_CRUZADO_CASO_B.md), §1, y [los tres rayos](CRITERIO_TRES_RAYOS.md).
Escribimos $m=c-3$, $n=c-2$, $g=c-1$.
En la ventana de la familia 6 suponemos $p=m$.
Las marcas $w,x,y$ son distintas y menores que $m$.
Sea $t=\min(w,x,y)$.
Las letras grandes son $t,\dots,m-1$.
La máxima ordinaria es $m-1$.

Sean $D,C$ disposiciones de $W_{c-3},W_{c-2}$.
La primera usa las letras $0,\dots,m-1$.
La segunda agrega $m$, tiene al menos tres parejas y deja sueltas $m,x$.
Una excepción $D$ tiene alguna continuación $C$, pero ninguna abierta.
La restricción $p=m$ ya es necesaria para tener cerradas por [proyección cruzada](PROYECCION_CRUZADA.md), §3.

**Proposición a mano, candidata.** En toda excepción $D$, la máxima ordinaria está emparejada en $W_{c-2}$.
En cada continuación $C$ orientada como en tres rayos, §5, integra el último bloque.

**Consecuencia.** Si $x=m-1$, no hay excepciones.
En particular, esto explica la ausencia observada en la [familia sin genéricas](CASO_B_SIN_GENERICAS.md), §§5.2 y 8.
Vale para todo tamaño y permite genéricas.
El [Lema de la pila](CASO_CRUZADO_CASO_B.md), §2, excluye esa rama en un primer prefijo malo.

## 2. Intercambio

Sea $D\to C$, con $C$ cerrada.
Invirtamos ambas disposiciones si hace falta para que $m$ preceda a todas las grandes.
Las posiciones se cuentan por letras desde uno.
Escribamos $a$ para la posición de $m$.
Sea $u$ una grande suelta de $C$, por ejemplo $x$.
Escribamos $b$ para su posición.
Sea $C'$ la disposición que intercambia $m,u$.

**Apertura.** La disposición $C'$ siempre es abierta.
Si hay una grande después de $u$ en $C$, vale (a) de tres rayos, §4.
La grande $u$ queda antes de $m$ en $C'$.

En otro caso, $u$ es la última grande.
Antes de $m$ solo puede haber una pareja inicial en $C$.
Desde la primera grande solo puede haber una pareja final.
Como hay tres parejas o más, existe una pareja $Q$ intermedia.
Está después de $m$ y antes de la primera grande.
En $C'$ leamos desde la derecha.
Encontramos a $m$, después a otra grande, después a $Q$ y finalmente a $u$.
Puede haber otros bloques entre ellos y en los extremos.
Así vale (b) de tres rayos, §4.

**Transición.** Escribamos $D_i,C_i$ para los prefijos de tamaño $i$, cuando existan.
Sea $N_d$ la cuenta de letras mayores o iguales que $d$.
Si falla $D\to C'$, algún corte $i$ de $D$ cumple estos tres requisitos.

1. $a\le i<b$.
2. El prefijo $D_i$ solo recibe servicio por (i) en $C$.
3. Para algún $u<d\le m$ tenemos $N_d(D_i)=N_d(C_i)$.

En efecto, los tamaños de los cortes no cambian.
Un prefijo de $C$ queda igual o pierde $m$ y gana $u$.
Todo servicio por (ii) se conserva.
El servicio por (i) solo puede perderse en $a\le i<b$.
Allí disminuyen en uno exactamente las cuentas en los umbrales del punto 3.
La igualdad en uno de ellos equivale a perder ese servicio.

En general puede aparecer un nuevo servicio por (ii) en $C'$.
Sí hay equivalencia cuando ninguna ordinaria anterior a $u$ supera a $u$.
En efecto, si $C_{i+1}$ existe, solo $m$ puede superar a $u$ en él.
Para (ii) se compara ese prefijo con $D_i\cup\{m\}$.
En umbrales $d>u$ ese conjunto ya aporta una letra.
En umbrales $d\le u$ las cuentas del destino no cambian.
Por tanto (ii) falla también en $C'$ cuando fallaba en $C$.

## 3. Consecuencias para el predecesor

Sea $D$ una excepción y sea $D\to C$.
Toda grande suelta $u$ de $C$ da una abierta por el intercambio.
Por tanto $D\to C'$ debe fallar.

**Máxima suelta.** Tomemos $u$ máxima entre las grandes sueltas de $C$.
Existe porque $x$ está suelta.
Toda ordinaria mayor que $u$ integra la pareja final, por tres rayos, §5.
En un corte que cumple 1 a 3, $C_i$ contiene solo a $m$ por encima de $u$.
Luego $D_i$ contiene alguna letra mayor que $u$, por 3.
Contiene solo una, por (i) en el umbral $u+1$.
Así una integrante de la pareja final ya apareció en $D$ antes de la posición $b$.
En particular $u<m-1$.
Esto prueba la proposición. $\square$

**Primera grande.** Tomemos ahora $u$ primera grande de $C$.
Es suelta, pues la única pareja posible con grandes es final y $x$ es suelta.
En un corte que cumple 1 a 3, $C_i$ contiene a $m$ y ninguna grande.
Por 3 y por (i) en el umbral $t$, $D_i$ contiene exactamente una grande.
Esa grande supera a $u$.
Así la primera grande de $D$ supera a la primera de $C$.
Su bloque no contiene otra grande.
Ambas conclusiones usan la orientación elegida para $C$.

Los dos intercambios admiten la equivalencia del §2.

## 4. Intento fallido

Probar la equivalencia del §2 para cualquier grande suelta falla.
Una variante del ejemplo propuesto en la revisión usa $c=12$ y $(w,x,y)=(7,4,8)$.
Tomemos
$$
 D=0\,1\,2\,3\,4\,7\,5\,6\,8,\qquad
 C=9\,[0\,1]\,[2\,3]\,5\,6\,4\,[7\,8].
$$
Es una cuaterna compatible del caso B.
El §5 de tres rayos da que $C$ es cerrada.
Intercambiemos $9$ con $u=4$.
Para $i=6$ tenemos
$$
 D_6=\{0,1,2,3,4,7\},\qquad C_6=\{0,1,2,3,5,9\}.
$$
Solo sirve (i), pues $C_7$ contiene tres letras de peso al menos cinco.
El umbral $d=7$ da igualdad en el punto 3.
Sin embargo, $C'_7=\{0,\dots,6\}$ permite (ii).
Se conservan ambas transiciones desde $D$.
En $C$ sirven por (i) los tamaños $1,3,5,6,7,8$.
Los tamaños $2,4,9$ usan (ii).
En $C'$ basta pasar los tamaños $6,7$ a (ii).

## 5. Control

[Revisión independiente en dos vueltas](REVISION_MAXIMA_EN_PAREJA.md).
[Programa](control_maxima.cpp) y [registro](maxima.log).
Desde la carpeta de esta nota se compila con C++17.

~~~sh
clang++ -std=c++17 -O3 control_maxima.cpp -o control_maxima
./control_maxima
~~~

Recorrimos $c=10,11$ con $p=m$, todas las ternas ordenadas de marcas y tres parejas.
Son todas las cantidades de parejas posibles en el caso B para esas cimas.
Para cada $C$ con $m,x$ sueltas comprobamos (a) y (b) de tres rayos.
Retuvimos las cerradas contando ambas orientaciones.
Para revisar los cambios orientamos cada una con $m$ anterior a todas las grandes.

Recorrimos cada predecesor compatible $D$.
No puede emparejarse $w$ por la terna $\{m,w,c\}$.
Tampoco pueden repetirse parejas de $C$.
Son todas las restricciones adicionales a $D$ por compatibilidad.
Agregamos bloques a $D$ descartando solo prefijos sin servidor en $C$.
Comparamos las letras de mayor a menor en cada regla de servicio.

Probamos cada grande suelta $u$.
Verificamos apertura tras el intercambio usando (a) y (b).
Contrastamos el servicio literal con la implicación y la equivalencia del §2.
Cuando se pierde la transición, controlamos las restricciones del §3 en los dos intercambios correspondientes.

| $c$ | Cerradas | Transiciones hacia cerradas | Con máxima suelta | Intercambios | Conservan la transición |
|---|---|---|---|---|---|
| 10 | 144 | 504 232 | 157 376 | 504 232 | 421 060 |
| 11 | 8 712 | 270 273 414 | 128 412 414 | 455 704 308 | 364 000 286 |

La columna con máxima suelta cuenta transiciones donde $m-1$ está suelta en $C$.
Una misma $D$ puede contarse varias veces por tener varias continuaciones.
El control no clasifica excepciones.
También verifica el ejemplo del §4.
No hubo discrepancias.
La prueba de la proposición no usa el control.
La máxima ordinaria emparejada permite excepciones, como en el caso B, §8.
Sigue pendiente excluir en general un primer prefijo malo en esa rama.
