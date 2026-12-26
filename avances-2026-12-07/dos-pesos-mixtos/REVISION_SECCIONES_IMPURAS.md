# Revisión de Construcción y rigidez con secciones impuras

25 de diciembre de 2026. Revisión independiente por otra instancia de Codex.
No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

No encontré objeciones de fondo.
La construcción basta para cualquier lista de pesos.
La necesidad requiere unicidad y representabilidad como indica el manuscrito.

### Ventanas y balance

Una sección está incluida en la siguiente si cada esquina tiene un testigo dominante.
Una esquina nueva tiene edad cero.
Si sobrevive, cada paso suma a su edad exactamente el espesor de la fila anterior.
Al desaparecer no puede reaparecer, por la inclusión de secciones.
El saldo de las edades a lo largo de su vida deja una duración.
Esto explica los términos negativos de (5).
Cada edad positiva coincide con un hueco en una fila que cumple (3).
La cancelación deja las masas de contracción y una pérdida por esquina nueva.

### Necesidad

La inducción ascendente prueba la representabilidad de todos los huecos.
Con una esquina efímera por fila incluye también todos los espesores.
En el caso general, los espesores ya son representables por hipótesis.
La fila inicial no tiene herencias, lo que permite descomponer $B$.

Bajo la unicidad, cada espesor representa un bloque de puntos.
Toda duración representa una unión de bloques consecutivos.
Para descomponer cada hueco sin repeticiones hace falta la segunda inducción.
En efecto, una suma de hueco y espesor puede cancelarse con otro hueco.
Este último participa a su vez en una suma mayor.
La inducción descendente termina en una masa de recta o de duración.
Al descomponer esa masa, la unicidad impone disjunción.

Para cada punto anterior y punto nuevo, la suma sobre sus superconjuntos da (6).
Las filas anteriores no contienen al punto nuevo por inducción.
Las posteriores no incorporan ninguno de los dos puntos.
Por eso sus términos de suma y de hueco se cancelan.
El término de duración cuenta precisamente las edades heredadas que contienen al punto anterior.
La suma ponderada de (6) agota todas las masas de huecos.
La positividad impide la presencia de puntos futuros.

La prueba con ternas fuerza un punto nuevo por fila.
Aplicar (5) a superconjuntos de un conjunto anterior junto con ese punto da (7).
La inversión descendente recupera las multiplicidades, incluso si coinciden varias edades.
No se exige una partición de los huecos antes de retirar las edades.

### Alcance de la hipótesis sobre los espesores

Tomá una recta de tres puntos con pesos $a,c,d$.
Agregá un punto exterior de peso $b$ con $a<b<a+c$.
Usá las cajas de lados
$$
 (a,b,c+d),\qquad (b,a+c,d).
$$
Su intersección mide $(a,b,d)$.
Con $[x]_t=1+\dots+t^{x-1}$, la unión da
$$
 [b]_t\big([a]_t[c+d]_t+t^a[c]_t[d]_t\big).
$$
Es la serie buscada por suma directa de la recta y la clase exterior.
Ambos maximales tienen grado $a+b+c+d-3$.

Sobre el primer eje, la primera fila tiene espesor $b-a$.
Su única esquina sobrevive a la fila siguiente porque $b<a+c$.
Si se cumple la unicidad (4), ese espesor no es representable.
De lo contrario, sustituí $b$ por $a$ y una representación de $b-a$.
Resultaría otra representación del total.

Por ejemplo, tomá $(a,b,c,d)=(8,12,14,15)$.
Las cajas miden $(8,12,29)$ y $(12,22,15)$.
Los espesores son cuatro y ocho.
Los huecos de la primera fila son 15 y 22.
La segunda tiene huecos 12, 14 y 19, con una edad cuatro.
La unicidad sola no garantiza la conclusión necesaria para ese eje.
Este ejemplo no excluye otros certificados ni otros ejes.

### Control independiente

Completé [el programa propio](revision_secciones_impuras/control.py) y [su registro](revision_secciones_impuras/control.log) antes de consultar los del autor.
Ejecutá el siguiente comando con las aserciones activas.

~~~sh
python3 -B revision_secciones_impuras/control.py
~~~

Recorrí los 33.861 ideales puros no vacíos de grado final cero a cuatro.
En 20.376 casos hubo alguna esquina heredada sobre el eje fijado.
Recuperé las duraciones mediante las primeras coordenadas de las cajas.
Comparé el balance con la serie obtenida enumerando los monomios.

Además fijé los pesos $(8,12,14,15)$.
La masa 49 admite una única representación no negativa, comprobada mediante programación dinámica.
Tomé las cuatro geometrías con una terna y un punto exterior.
Para esas series, todo certificado tiene dos maximales.
Enumeré las 635.628 parejas de cajas con suma de lados 49.
Filtré mediante volumen y comparé los numeradores completos.
Las 216 coincidencias dieron los siguientes recuentos sobre el primer eje.

- En 96 casos hubo una esquina heredada.
- En 120 casos hubo una esquina efímera en cada fila.
- En 144 casos todos los espesores fueron representables.

Las 120 elecciones con esquinas efímeras satisfacen la representabilidad.
Las 144 representables cumplen el balance (3) con sus grupos reales.
Las otras 72 no cumplen la hipótesis de representabilidad para ese eje.

### Plano afín

Reconstruí las 16 cajas usando solo los cortes de nacimiento.
La última fila conserva precisamente una esquina, de edad $a_0$.
Contrasté las masas de cada fila con las rectas originales.
Calculé el numerador de la unión mediante las intersecciones de cajas.
Coincidió con el numerador de rectas en los 280 casos siguientes.

- Usé $d=100,101,150,1250$ y pesos centrales $1,2d,10^8$.
  Probé tanto las referencias como sus levantamientos.
- Para $d=100$ tomé las 256 elecciones de signos en las ocho coordenadas exteriores.
  Multipliqué la referencia por nueve y perturbé cada peso exterior en una unidad.

También comprobé la exclusión de pilas reales con último centro cuatro.
En $d=100$ probé los dos centros anteriores ordenados.
Para cada orden de bloques de la penúltima fila comprobé ambas transiciones por separado.
Esto cubre las 691.200 elecciones de órdenes de las tres últimas filas.
Ninguna sirve.
Expresé las 256 sumas exteriores como polinomios en $d-100$.
Cada diferencia positiva en cero tiene ambos coeficientes restantes no negativos.
Los empates corresponden a polinomios idénticos.
Así los fallos de referencia persisten para todo $d\ge100$.
La perturbación del cono cambia cada diferencia en menos de la unidad escalada.
El levantamiento mantiene también esas desigualdades.
Este cálculo complementa la prueba anterior citada por el autor.

## Segunda vuelta

Releí la construcción de la última fila y las ventanas del ejemplo.
Las desigualdades estrictas conservan margen y los ceros son identidades de conjuntos.
El peso central no interviene en las comparaciones de ventanas.
El levantamiento satisface la cota del cono.
Revisé el programa del autor y reproduje su registro sin diferencias.
La separación se refiere al centro prescrito.
No encontré objeciones pendientes. El resultado queda como candidato a mano.
