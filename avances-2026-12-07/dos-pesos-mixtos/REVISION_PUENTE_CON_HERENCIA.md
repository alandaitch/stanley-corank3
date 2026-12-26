# Revisión independiente de Puente con herencia

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

Ningún humano revisó este texto.
Se revisa [Puente con herencia](PUENTE_CON_HERENCIA.md).
Se usa la construcción de [Secciones impuras](SECCIONES_IMPURAS.md), §§1 a 3.

## 1. Control independiente de las pilas puras

Escribí el [programa](revision_puente_con_herencia/control.py) antes de consultar los programas del autor.
Use Python 3.10 o posterior.
Consulte el [registro](revision_puente_con_herencia/control.log).

Los índices empiezan en cero y los pesos son no decrecientes.
La fila $t$ inserta el punto $t$ sobre los $t$ anteriores.
Tomo todas las particiones de esos puntos en grupos de uno o dos elementos.
Cada pareja $\{u,v\}$ de la partición crea la terna $\{u,v,t\}$.
Prohíba las parejas ya utilizadas en cualquier terna.
Anote también como usadas las parejas $\{u,t\},\{v,t\}$.
Así se generan una sola vez todos los sistemas de ternas etiquetados permitidos.
La fila dos puede tener una sola parte.
En ese caso carece de cortes propios y los tres puntos iniciales son colineales.
La primera fila efectiva será la siguiente.

Para un subconjunto $X$ escriba $w(X)=\sum_{i\in X}a_i$.
En una fila pura, cada corte propio es el peso de un prefijo de grupos.
El corte anterior $A$ se cubre mediante el corte nuevo $B$ si
$$
                    0\le w(B)-w(A)\le a_{t-1}.
$$
Para probarlo en todo el cono ordenado basta sustituir los pesos indicadores de sufijos.
Equivale a que cada sufijo de los $t$ puntos anteriores
corte a $B$ en tantos elementos como a $A$, o en uno más.
Es la función de comparación de la primera parte del programa.

Para cada posible partición se enumeran todas las permutaciones de sus grupos.
A cada orden corresponde un bit.
Para cada $A$ junte los bits de los órdenes que tienen algún $B$ adecuado.
Para cada orden anterior interseque estas listas de bits sobre sus propios cortes.
Quedan todos sus sucesores posibles.
Desde una familia de órdenes anteriores alcanzables tome la unión de sus sucesores posibles.
Al elegir la siguiente partición conserve solo los bits que le corresponden.
Se obtiene por inducción exactamente el conjunto alcanzable en cada paso.

La última fila sobre nueve puntos se procesa por bloques de particiones de igual tamaño.
Para cada partición solo interesa si algún orden sirve.
Un bloque de $k$ bits de órdenes lleva un byte adicional inicialmente nulo.
Al sumar $2^k-1$ aparece un acarreo a ese byte exactamente para un bloque no vacío.
Ese acarreo no sale del byte adicional.
Los tamaños $k$ son factoriales desde $4!$, todos múltiplos de ocho.
Esto explica la compresión final a un bit por partición.
Las prohibiciones de parejas se aplican también en la última fila.

## 2. Un corte del cono y una esquina heredada

Para los sistemas restantes uso un plano $a_i+a_j=a_k$, con $i<j<k$.
Los dos semiconos se ensayan por separado.
Cada mitad usa una pila fija con una herencia total a lo sumo.
La herencia solo se admite si la fila previa contiene una pareja.

**Comparación de formas.**
Use las variables $z_0=a_0$, $z_v=a_v-a_{v-1}$ para $v>0$.
Los coeficientes del plano son $+1$ en $P=[0,i]$, $-1$ en $N=(j,k]$.
En las demás posiciones $Z$ son cero.
Para probar una forma no negativa cuando $a_i+a_j\ge a_k$, pruebe
los ejes de $P\cup Z$ y las sumas de ejes respectivos de $P,N$.
En efecto, distribuya la masa de $N$ entre las capacidades de $P$.
La masa sobrante queda en ejes simples.
Para la otra mitad intercambie $P$ y $N$.
El programa calcula los mínimos de coeficientes sobre esos tres conjuntos.
La suma de los mínimos de $P,N$ comprueba simultáneamente todas las sumas de dos ejes.

**Generación independiente de las filas impuras.**
Sea $b=t-1$ el último índice previo.
El programa solo busca herencias del lado $a_i+a_j\ge a_k$ con $j<b\le k$.
Basta la suficiencia del ensayo.
Elija una permutación de los grupos reales sin alterar sus elementos.
Corte la lista en dos tramos entre dos parejas consecutivas.
En el tramo que no contiene $b$ inserte una parte extra de masa $a_b$.
No la coloque junto a la separación.
Cada tramo contiene así una copia de $b$.

Recorra ahora los huecos de la lista aumentada.
Parta de $x=0$.
Para un hueco $G$ defina $q'=x+w(G)$.
Use $x'=q'$ salvo al terminar el primer tramo.
Allí ponga $x'=q'-a_b$ y declare heredado el intervalo $[x',q']$.
En ese momento se ha sumado $a_b$ y se lo resta.
Después solo se suma una vez más.
Así los extremos se representan mediante subconjuntos, sin multiplicidades.
La suma final es la masa de los puntos anteriores.
Hay una sola edad positiva y una parte extra de esa edad.
Las esquinas nuevas son tantas como los grupos reales menos uno.

La posición $x'$ crece estrictamente al sustituir por uno todos los pesos.
Lo mismo vale para $q'$ porque la separación queda entre parejas.
El programa puede ordenar las esquinas por la cardinalidad del conjunto de $x'$.
Prueba que ambos extremos son no decrecientes en el semicono.
Como las diferencias son formas no nulas, son positivas en su interior.
Los extremos auxiliares tampoco causan igualdades porque quedan huecos positivos antes y después.
Esto verifica las desigualdades de Secciones impuras, (1), en el interior.

**Transición.**
Cada fila se registra mediante dos conjuntos $V,W$.
El primero contiene los subconjuntos de sus cortes puros.
El segundo contiene los extremos izquierdos de sus esquinas heredadas.
Una fila nueva hereda correctamente una esquina cuando su extremo izquierdo pertenece a $V$ anterior.
El otro extremo se obtiene sumando $a_b$.
Para cada intervalo nuevo $[X,Y]$ se forman dos listas de cortes anteriores admitidos.

- Para uno puro $A$, pruebe $w(A)\le X$ y $Y\le w(A)+a_b$.
- Para uno heredado $A$, pruebe $w(A)\le X$ y $Y\le w(A)+a_{b-1}+a_b$.

En el segundo caso $A$ no contiene $b-1$ por la generación de la herencia.
Para cada lista tome la unión sobre todos los intervalos nuevos.
Se exige que contenga el conjunto anterior correspondiente.
Es precisamente el ensayo de ventanas, incluyendo el paso posterior a una herencia.
En cada fila alcanzable se conserva el menor coste anterior de herencias.
Esto basta porque las futuras pruebas solo usan la fila y el coste acumulado.
Se prohíbe exceder una herencia total.
En la última fila basta detectar una opción alcanzable.

## 3. Resultados del control

| Puntos | Puras en todo el cono | Pendientes | Pendientes después del corte |
|---:|---:|---:|---:|
| 4 | 5 | 0 | 0 |
| 5 | 26 | 0 | 0 |
| 6 | 271 | 0 | 0 |
| 7 | 5 582 | 14 | 0 |
| 8 | 231 480 | 97 | 0 |
| 9 | 21 274 289 | 12 651 | 0 |

Para siete puntos el plano $125$ cubre los catorce pendientes.
Para ocho se usaron $125,136,246$ con 87, 5 y 5 respectivamente.
Para nueve se usaron en orden
$$
               125,\ 136,\ 237,\ 247,\ 246,\ 457,\ 013,\ 024,\ 023,\ 014,\ 036.
$$
Las cantidades cubiertas por primera vez son respectivamente
$$
               6943,\ 3949,\ 532,\ 628,\ 409,\ 134,\ 14,\ 12,\ 4,\ 4,\ 22.
$$
Los códigos de tres cifras indican los índices del plano.
Cada sistema pendiente usa un solo plano y una pila en cada mitad.
No se afirma que los sistemas pendientes necesiten herencia en otros procedimientos.

## 4. Lectura de la prueba y de los bloques

En la primera vuelta verifiqué la regla de intervalos en el interior y la frontera.
En la frontera bastan las dos listas débilmente crecientes y el balance de huecos.
Los rectángulos de una edad positiva siguen siendo exactamente los de la fila previa correspondiente.
Desde cualquier monomio se puede llegar por divisibilidad a una esquina de edad cero.
Las franjas de ancho nulo desaparecen de la suma.
Por tanto permanecen tanto la pureza como el cálculo de la serie.

Señalé una precisión sobre el único extremo de masa auxiliar cero.
Ese extremo sirve para concatenar listas.
La fórmula de franjas se aplica a la fila completa de masa positiva.

La restricción a un prefijo preserva todas las pruebas de ventanas necesarias.
Si el plano usa algún índice agregado, basta tomar los agregados suficientemente grandes.
Así se aplica una de las ramas a todos los pesos originales.
El control independiente ensaya también directamente cada tamaño entre cuatro y ocho.

En el §4 las ternas auxiliares no repiten ninguna pareja.
Dos que la compartieran pertenecerían a una misma recta real.
Sería necesario entonces un grupo de al menos tres puntos anteriores dentro de $B$.
Las filas auxiliares antes del bloque carecen de parejas.
La prohibición de herencia desde esas filas garantiza una primera fila puntual.
Una herencia interna al bloque usa siempre el espesor real del centro previo.

La masa exterior se conserva porque se insertan solo puntos de $B$ en el bloque.
La unión de las partes es un corte interior si ambas tienen masa positiva.
El corte de unión se traslada por el espesor previo.
En las partes exteriores, el último corte admisible por distancia deja defecto
menor o igual a ese espesor, por la cota de cada hueco exterior siguiente.
Al cambiar de bloque, la primera fila puntual permite el primer corte que alcance $x$.
Este es interior porque $0<x<M$ en la fila anterior.
La positividad persiste incluso en la frontera por las máscaras interiores propias y no vacías.
Así no quedan condiciones pendientes entre bloques.

## 5. Segunda vuelta

La versión final aclara el extremo formal de masa auxiliar cero.
Aclara también la positividad de los extremos utilizados al cambiar de bloque.
Revisé la tabla de comparaciones del autor y la generación recursiva de todos los sistemas.
Las máscaras de parejas utilizan a lo sumo 36 bits.
La tabla de comparaciones por diferencias incluye ambos signos de los once planos.
En toda respuesta aceptada se verifican nuevamente los intervalos y las tres reglas.
La política de descarte de estados no es necesaria para certificar respuestas positivas.

Compilé el programa del autor en C++17 con aserciones.
Reproduje ambos registros sin diferencias.
No quedan objeciones.
