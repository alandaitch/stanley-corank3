# Corrango tres con peso total de cada recta hasta cuatro

Sea $N$ una matroide sin lazos, de rango tres.
Los puntos son sus clases paralelas. Sus pesos cuentan los elementos originales.
Supongamos que toda recta de $N$ tiene peso total hasta cuatro.
Entonces el vector $h$ de $N^*$ admite una representación monomial pura.
La cantidad de puntos y la cantidad de clases dobles pueden crecer sin límite.

## El caso de un punto de peso tres

Si un punto $p$ pesa tres, cada otro punto pesa uno.
Cada recta por $p$ contiene exactamente otro punto.
Al quitar $p$, resulta una matroide simple $Q$.
Si $Q$ tiene rango tres, usamos un certificado puro del teorema del dual simple.
La escalera de $N/p$ tiene todas las partes unitarias.
Contiene la proyección del certificado, pues éste alcanza grado $|Q|-3$.
El pegado de las tres capas, demostrado en la sección 6.2 del informe inicial, da el resultado.
Si $Q$ tiene rango dos, usamos su escalera en tres alturas.
En efecto, el soporte de $p$ es un colazo de la simplificación.
El vector $h$ dual resulta del producto por $1+y+y^2$.
No puede haber un punto de peso cuatro en rango tres bajo nuestra hipótesis.

## Déficit en los dos últimos grados

Supongamos ahora que cada clase pesa uno o dos.
Sean $W$ el peso total y $d=W-3$.
Escribamos $u$ para las rectas de peso cuatro y $v$ para las de peso tres.
Ambas letras denotan cantidades.
El ideal lleno en tres variables tiene $\binom{h+2}{2}$ monomios de grado $h$.
Truncamos ese ideal en grado $d$.

Un conjunto es independiente en $N^*$ cuando su complemento genera $N$.
Todo complemento de tamaño cinco o mayor genera por hipótesis.
Los complementos no generadores de tamaño cuatro son exactamente las $u$ rectas de ese peso.
Cada complemento no generador de tamaño tres toca al menos dos clases.
En consecuencia determina una recta única.
Hay $4u+v$ complementos de ese tipo.
El uniforme de rango $d$ sobre $W$ elementos tiene el vector del ideal lleno.
Esto se deduce de $(1-y)^{d-W}=(1-y)^{-3}$ hasta grado $d$.
Cada independiente de tamaño $i$ aporta $y^i(1-y)^{d-i}$ al vector $h$.

Por tanto el déficit ante el ideal lleno se expresa como

$$
 u y^{d-1}(1-y)+(4u+v)y^d
    =u y^{d-1}+(3u+v)y^d .
$$

Para $W=3$ usamos directamente $\{1\}$ y terminamos.
Desde ahora $W\ge4$ y $d\ge1$.

## Cuántos huecos caben

Sean $t$ y $s$ las cantidades de puntos dobles y unitarios, respectivamente.
Escribamos $s=2l+e$, con $e$ igual a cero o uno.
Pongamos $m=t+l$ y $L=\binom m2$, de modo que $W=2m+e$.
Denotemos por $b_{211}$ las rectas con pesos $2,1,1$.
Análogamente, $b_{1111}$ y $b_{111}$ cuentan los otros perfiles indicados.

Dos puntos dobles determinan una recta de peso cuatro sin terceros puntos.
Por cada punto doble, las parejas unitarias que forman triples con él son disjuntas.
En consecuencia

$$
 u=\binom t2+b_{211}+b_{1111},\qquad b_{211}\le tl .
$$

Las rectas de cuatro unitarios consumen seis parejas unitarias distintas.
Por eso $b_{1111}\le\lfloor \binom s2/6\rfloor\le\binom l2$.
La última desigualdad vale para $l\ge4$ sustituyendo $s\le2l+1$.
Para $l=0,1,2,3$, los respectivos máximos del piso son $0,0,1,3$.
Resulta $u\le L$.

Una recta de peso tres contiene tres unitarios o un punto de cada tipo.
Los pares mixtos aparecen dos veces por recta de perfil $2,1,1$.
El conteo da

$$
 v+2u=t(t-1)+ts+b_{111}+2b_{1111}.
$$

Tres pares unitarios por triple y seis por cuádruple dan
$b_{111}+2b_{1111}\le\lfloor\binom s2/3\rfloor$.
Si $e=0$, esta última cota es hasta $l(l-1)$.
Para $l\ge2$ se comprueba multiplicando por tres.
Los casos $l=0,1$ se verifican directamente.
Si $e=1$, la cota es hasta $l^2$.
Así obtenemos las dos disponibilidades necesarias:

$$
       u\le L,\qquad v+2u\le 2L+em .
$$

## Construcción por paridades

De los monomios de grado $d-1$ borramos $u$ con paridad $(0,0,e)$.
Hay exactamente $L$ candidatos.
En efecto, después de quitar el exponente obligatorio $e$, dividimos los restantes por dos.
El grado resultante es $m-2$, con $\binom m2$ ternas.

Cada monomio borrado obliga a borrar tres múltiplos de grado $d$.
Son $3u$ monomios diferentes.
En efecto, sus paridades identifican la variable usada, que recupera el divisor marcado.
Las tres paridades alcanzadas son la inicial con una coordenada invertida.

Si $e=0$, cada paridad alcanzada contiene $L$ monomios de grado $d$.
Si $e=1$, sus tamaños son $L,L,L+m$.
Estos valores salen restando los exponentes obligatorios y dividiendo por dos.
De las tres clases alcanzadas, elegimos las dos mayores.
En ellas quedan disponibles $2L+em-2u\ge v$ monomios.
Borramos exactamente $v$ adicionales en esas dos clases.
El ideal resultante realiza todos los coeficientes calculados.

Comprobemos la pureza. En cada grado son posibles cuatro paridades totales.
Desde cualquier paridad inferior se alcanzan tres superiores, al multiplicar por las variables.
La cuarta se obtiene invirtiendo simultáneamente las tres coordenadas.
Este emparejamiento entre paridades omitidas es biyectivo.
Por tanto todo monomio inferior de otra paridad alcanza la clase superior nunca tocada.
Un monomio superviviente de paridad $(0,0,e)$ usa la tercera clase alcanzada.
Su múltiplo allí no pudo provenir de otro divisor marcado, por unicidad del eje.
Tampoco figura entre los $v$ borrados adicionales.
Finalmente, cada monomio de grado $d-2$ tiene tres múltiplos de paridades diferentes.
A lo sumo uno fue borrado en grado $d-1$.
Todos los monomios alcanzan grado $d$. El cierre por divisores sigue de la construcción.
Esto demuestra el teorema.

## Control

El programa peso_cuatro.py genera incidencias concretas y enumera todos los monomios del certificado.
Compara cada coeficiente con un conteo de independientes del dual por complementos.
Los archivos de revisión independiente son rev_peso4.py y rev_peso4.log.
La prueba no depende de las muestras.
