# Revisión independiente del pegado circular

25 de diciembre de 2026. Segunda lectura por Codex (OpenAI).

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera vuelta

Leí [Pegado circular](PEGADO_CIRCULAR.md) y escribí mi comprobación antes de consultar el programa del autor.
La demostración candidata es a mano.

**Suma de las piezas.**
Sea $k$ el número de copias elegidas en un complemento de independiente del dual.
Su contribución a la serie $h$ es $t^{n-k}(1-t)^{k-3}$.
Fijar su soporte y sumar por puntos da la fórmula de la nota.
Los soportes tricolores generan por la condición de rectas.
Cada soporte generador de a lo sumo dos colores pertenece a un único sumando local.
En particular un soporte monocromo de color $A$ se asigna a $J_{AB}$ por la obligación de tocar el primer bloque.
La restricción $x<a$ y sus rotaciones separan todas las piezas.
El único descenso a revisar fuera de una pieza trasladada es a través de su cara inferior de traslación.
El bloque central cubre una parte y la condición $P_A\subseteq R_A$ cubre exactamente el resto.
La pureza sigue de los grados y del cierre.

**Ventanas y apoyos.**
En las dos primeras partes de $J_{AB}$ los intervalos verticales de una columna son consecutivos.
En el cambio de la franja $i$ a la siguiente, la altura anterior menos la nueva es
$$
 a_{i+1}-e_{M_i}(y)+e_{M_{i+1}}(y).
$$
Así las ventanas garantizan la monotonía con el signo requerido.
La última sección en $y<b$ es $E(A)$.
La tercera parte se apoya en ella por la proyección en $x,z$.
La sección en $x=a-1$ recibe solo la escalera del último centro.
La proyección en $x,y$ satisface entonces el apoyo circular.
Las verificaciones siguen valiendo con una sola parte en una palabra y con certificados internos vacíos.

**Parejas.**
Las palabras de los ordinarios refinan la primera de los centros.
En un paso entre centros, abrir previamente la pareja cruzada de llegada deja sobre el primer tramo dos familias de cortes múltiplos del máximo común divisor.
La cota por la mayor parte de salida menos ese divisor da la ventana.
En el segundo tramo se pueden perder cortes, lo que aumenta el extremo de llegada y favorece la desigualdad.
Esto último también explica el cierre de la pareja cruzada.
Las cajas internas del uniforme se parametrizan por los extremos del soporte.
Sus proyecciones se verifican porque dos índices consecutivos de corte no pueden desaparecer al agrupar parejas disjuntas.

**Familia.**
En la primera versión se pedía que $m-1$ fuera coprimo con tres.
Propuse quitar esa condición.
El período tres de $q_i+q_\infty$ implica $q_{i-3}=q_{i+3}$.
Los dos índices son distintos para todo $m$ par al menos seis.
Como forman una pareja del centro $i$, queda $q_\infty+q_i=0$.
Así se anulan todos los centros numéricos y las dos clases de parejas terminales fuerzan cero en el resto.
La prueba excluye el núcleo uniforme indicado y no excluye otros núcleos.

## 2. Comprobación independiente

El [programa](revision_pegado_circular/revisar_pegado.py) produjo el [registro](revision_pegado_circular/revisar_pegado.log).
Ejecute con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B revision_pegado_circular/revisar_pegado.py
~~~

Para cada pareja de ordinarios reconstruí el centro a partir de su punto medio módulo $m-1$, o del índice finito cuando aparece $\infty$.
Completé las rectas ordinarias a partir de los pares libres.
Verifiqué que los pares no se repitan y calculé el rango binario de las ternas por eliminación.
Formé las cajas y registré las celdas de cada columna mediante una máscara de bits.
Controlé disjunción, pureza y cierre en los tres ejes.
Conté las celdas por grado una por una y comparé con la serie de los independientes del dual.

En detalle, el número de complementos generadores con $k\ge3$ copias elegidas es
$$
 f_k=\binom nk-\sum_L\binom{w(L)}k+\sum_p(d_p-1)\binom{w_p}k,
$$
donde $d_p$ cuenta las rectas por $p$.
Un no generador con dos o más puntos de soporte está en una única recta.
Uno con un solo punto se descontó en cada recta por ese punto.
Apliqué la transformación $\sum_{k\ge3} f_k t^{n-k}(1-t)^{k-3}$.

Para cada tamaño del §4 usé primero pesos uno.
Después, con bloques e índices locales desde cero, alterné los pesos uno y dos para ordinarios y tres y cuatro para centros.
La alternancia se invierte en el segundo bloque.
Toda pareja ordinaria pesa a lo sumo cuatro y el máximo común divisor de esos pesos individuales es uno.
Así se cumplen las cotas.

| $m$ | Rango binario | Cajas | Celdas con pesos uno | Celdas con pesos alternados |
|---|---:|---:|---:|---:|
| 6 | 36 | 541 | 7086 | 108984 |
| 8 | 48 | 985 | 17200 | 265698 |
| 10 | 60 | 1561 | 34070 | 527618 |
| 12 | 72 | 2269 | 59424 | 921743 |
| 14 | 84 | 3109 | 94990 | 1475074 |
| 16 | 96 | 4081 | 142496 | 2214610 |

Para el criterio del §2 añadí un caso con tres bloques de cuatro puntos.
Los tres primeros puntos de cada bloque se alinean con el último del bloque precedente.
Estas tres rectas disjuntas son las únicas largas.
En cada bloque el certificado interno es la escalera de los tres primeros puntos por un intervalo del peso del último.
Las primeras palabras tienen puntos individuales.
La última agrupa los tres primeros puntos del bloque siguiente.
Así solo se pierden cortes.
La escalera interna cabe en la de los cuatro puntos.
La otra proyección cabe en el rectángulo de la terna agrupada y el punto restante.
Con los pesos del programa, de suma 40, resultan 46 cajas y 7036 celdas.

## 3. Segunda vuelta

La versión ampliada del §4 incorpora la pareja a distancia tres y trata también $m=10,16$.
Leí el programa del autor y comprobé las elecciones de palabras y la comparación del numerador.
Aclaró también la referencia a la primera parte del §2.
En mi control ajusté el orden de los ordinarios para que refine literalmente el de los grupos del primer centro.
La versión anterior ya comprobaba cierre y serie con otro orden de puntos sueltos.
El ajuste conserva todas las cifras.
Reproduje ambos registros.
Los controles son ilustrativos.
No encuentro objeciones matemáticas pendientes.
