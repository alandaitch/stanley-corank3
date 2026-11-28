# Tres rayos concurrentes con dos familias de pesos independientes

Todos los puntos están sobre tres rayos por $p$.
Llamamos $A,B,C$ a sus conjuntos de puntos distintos del centro.
Toda recta distinta de los rayos contiene a lo sumo un punto de cada conjunto.
Así, para cada $u\in A$, sus triples transversales forman un emparejamiento entre $B$ y $C$.

**Teorema.** Supongamos que cada pareja de $A\times B$ participa en una triple transversal.
Los puntos de $C$ tienen peso uno.
Entonces los pesos de $p$, de todos los puntos de $A$ y de todos los puntos de $B$
pueden elegirse independientemente. El dual admite una O-sucesión pura.

También se permite peso común $c$ en $C$ si cada peso de $B$ es múltiplo de $c$.
La condición de cubrir todas las parejas puede debilitarse.
Para cada $u\in A$, contemos cuántos puntos de cada peso de $B$ empareja.
Basta que estos vectores formen una cadena bajo comparación coordenada.
Esto permite una cantidad arbitraria de parejas ordinarias y triples transversales.

**Prueba.** Denotemos por $b_j$ los pesos de $B$, por $b_*$ su máximo y por $n$ la cardinalidad de $C$.
Retiremos inicialmente todo $A$.
La contracción en $p$ es un rectángulo $E$ de anchura $\sum_jb_j$ y altura $nc$.
Dividamos esa anchura en partes $b_j$, colocando $b_*$ en primer lugar.
Dividamos la altura en partes $c$. Marquemos los vértices superiores derechos de todas las subceldas.
Cada subcelda aporta $[b_j][c]$, exactamente la recta exterior determinada por sus dos puntos.
Estas son las únicas exteriores antiguas.
Luego $E$ es una pared marcada válida para todos los pesos del centro.

Fijemos el emparejamiento con el vector máximo de conteos.
Su composición tiene una parte $b_j+c$ por cada pareja y una parte por cada punto suelto.
Los vectores menores se obtienen deshaciendo algunos de esos pares.
Para cada valor $b_j$, deshagámoslos de forma anidada en una lista fija.
Sustituimos entonces la parte $b_j+c$ por $b_j,c$ en posiciones contiguas.
Se recuperan exactamente las masas reales, independientemente de los nombres de los puntos.
Ordenemos las bandas de $A$ por sus vectores crecientes.
Cada corte oriental aparece también en la composición occidental.
Por tanto el [teorema de espesores](RESTAURACION_CON_ESPESORES.md) construye el rectángulo $R$,
con la anchura independiente del punto correspondiente en cada banda.

Soldemos $R$ al oeste de $E$, trasladando $E$ por la anchura total de $R$.
Probemos directamente que ninguna marca antigua acorta las distancias dentro de $R$.
Todo corte de la última banda es múltiplo de $c$ y los saltos son hasta $b_*+c$.
Para toda marca $(y,z)$ de $E$, el entero $z+1$ es múltiplo de $c$.
Desde allí la distancia hasta la siguiente marca de la última banda es hasta $b_*$.
En efecto, entre múltiplos de $c$ puede esperarse hasta el tamaño del salto menos $c$.
También $y\ge b_*-1$, porque la primera parte de anchura era $b_*$.

Cualquier camino desde el borde de $R$ hasta esa marca debe avanzar $y+1$ veces al este.
Si el camino empieza más abajo, puede imitar las subidas y llegar a una marca propia.
Le bastan a lo sumo $b_*\le y+1$ pasos adicionales.
Por tanto ninguna salida hacia $E$ mejora la distancia interna.
Los caminos desde $E$ no alcanzan $R$, situado al oeste.
El [pegado planar](RESTAURACION_CON_ESPESORES.md) conserva ambas identidades y sirve para todo peso de $p$.
Esto demuestra el teorema, incluida la variante anidada. □

En un cuadrado latino de orden $n$, las parejas de filas y columnas asignan los símbolos.
Tomándolos sobre el tercer rayo, cada emparejamiento es perfecto.
El resultado admite $2n+1$ pesos enteros libres.
No hace falta que el cuadrado provenga de un grupo ni de una geometría representable.

## Dos pesos homogéneos sin divisibilidad

Supongamos ahora que los pesos en $B$ son iguales a $b$ y los de $C$ iguales a $c$.
Las clases de $A$ siguen siendo independientes.
Cualesquiera emparejamientos forman una cadena por su cantidad.
Sean $m=|B|$, $n=|C|$ y $h$ la máxima cantidad de parejas por punto de $A$.
La composición gruesa tiene $h$ partes $b+c$, más $m-h$ partes $b$ y $n-h$ partes $c$.
Sean $S$ sus subsumas y $\delta=\min_{t\in S}|t-mb|$.
Entonces las dos orientaciones cilíndricas prueban Stanley para $a\ge\max(1,\delta)$.

En efecto, ordenemos primero la subsuma de masa $t$ elegida.
Si $t\ge mb$, dispongamos $E$ con altura $mb$ y anchura $nc$.
Como $t$ es corte de todas las columnas, para cualquier $z<mb$ se alcanza una marca hasta $t-1$.
En el borde del rectángulo amplio, la primera coordenada longitudinal omitida será al menos
$$a+mb+nc-1-(t-1)\ge nc.$$
Al avanzar desde el oeste hasta ese borde, las bandas anteriores no requieren más distancia que ese camino.
Sobrevive toda la intersección con $E$.
Si $t<mb$, usemos la subsuma complementaria y la orientación de altura $nc$.
Da el mismo margen $mb-t$.
El cálculo del polinomio procede como en el teorema de espesores.

Para un cuadrado latino completo, $m=n=h$, y $\delta$ es la distancia de $nb$ al múltiplo más próximo de $b+c$.
En particular sirve cualquier peso central cuando $(b+c)/\gcd(b,c)$ divide $n$.

El [verificador de rayos heterogéneos](redes_latinas_ponderadas.py) reconstruye cada geometría y su ideal.
El [control de subsumas](tres_rayos_heterogeneos.py) comprueba también ambas orientaciones.
[Registro de redes](redes_latinas_ponderadas.log) · [Registro de subsumas](tres_rayos_heterogeneos.log)

La [auditoría independiente del teorema inicial](../geometry/rev_redes_de_latinas.py) reconstruye los soportes.
Su [registro](../geometry/rev_redes_de_latinas.log) incluye geometrías racionales y cuadrados parciales.

Un [segundo auditor](../hall/rev_tres_rayos_latinos.py) verificó expresamente ambas orientaciones para $\delta$.
Su [registro](../hall/rev_tres_rayos_latinos.log) comprende 67 placas y 27.102.710 monomios.
