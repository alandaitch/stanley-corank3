# Tres paredes para una pila uniforme con orden de eliminación independiente

Consideremos tres centros independientes y puntos exteriores en posición general.
Cada recta larga contiene un centro y dos exteriores.
Los centros definen tres emparejamientos entre los exteriores.
Todos los pesos son enteros positivos independientes.

**Teorema.** Con hasta doce exteriores, el vector del dual admite un ideal puro.
El cálculo finito siguiente cubre simultáneamente todos los pesos positivos.
También puede prolongarse cada lado del triángulo central mediante extensiones principales.
Para esta última conclusión pedimos que las tres paredes hayan dado un certificado cúbico.
La última sección precisa la excepción auxiliar.

## La pila del núcleo

Sea $W$ la masa exterior total. Elijamos dos órdenes exteriores $\tau,\pi$.
Eliminemos los puntos según $\tau$.
En la fila $i$, la escalera es la composición de supervivientes ordenados según $\pi$.
Sea $P_i$ la masa eliminada hasta $i$ inclusive.
Tomemos las cajas con anchuras
$$ (c,W-P_i-c,P_i) $$
para cada corte propio $c$ de esa composición.
Se conservan las filas con al menos dos puntos posteriores.
Todos los ápices tienen grado $W-3$.

**Prueba.** Al pasar de una fila a la próxima, se elimina una parte $a$.
Cada corte siguiente $d$ coincide con un corte anterior $d$ o $d+a$.
El rectángulo de la fila anterior domina entonces al siguiente.
La unión de cajas tiene así exactamente la escalera indicada en cada piso.
La banda de la fila $i$ tiene altura $w_{\tau_i}$.
La primera coordenada de altura vertical empieza en $P_{i-1}$, tomando $P_0=0$.
Su polinomio es $t^{P_{i-1}}[w_{\tau_i}]_t H_{E_i}$.
La [identidad por soportes](MARCAS.md) da los mismos sumandos para el uniforme.
Un soporte generador tiene una primera clase tocada en el orden de eliminación.
A partir de ella debe tocar dos clases posteriores distintas.
Esto demuestra también la identidad cuando quedan sólo tres clases.
Todos los órdenes $\pi,\tau$ son admisibles. $\square$

## La proyección horizontal

Ordenemos los pesos por tamaño. Llamemos $M,N,f$ a tres clases de mayor peso, en orden.
También denotamos así sus pesos, resolviendo empates arbitrariamente.
Tomemos un emparejamiento $A$ donde $M,N$ estén en grupos diferentes.
Elijamos $f$ primero en $\tau$, dejando $M,N$ para las últimas dos eliminaciones.

Ordenemos los grupos de $A$ con el grupo de $M$ primero y el de $N$ último.
Si $f$ comparte uno de estos grupos, esa condición prevalece.
Construyamos $\pi$ sobre los supervivientes de $f$, respetando el orden de grupos.
Antes del grupo de $f$, ordenemos cada pareja de mayor a menor.
Después, ordenemos cada pareja de menor a mayor.
El grupo de $f$ conserva solamente su compañero.
Así los extremos de $\pi$ son $M,N$. Podemos invertir todo e intercambiar esos extremos.

La primera escalera de la pila contiene todas las proyecciones horizontales.
Para su corte $c$ necesitamos una frontera de $A$ dentro de $[c,c+f]$.
Antes del grupo de $f$, cada frontera anterior sirve exactamente.
Dentro de una pareja, sirve su final, pues el segundo peso no supera $f$.
Después del grupo de $f$, las fronteras reaparecen sumando $f$.
Dentro de una pareja sirve la frontera previa.
Ella está en la ventana porque el primer peso de esa pareja no supera $f$.
En el grupo de $f$ queda un único superviviente, sin cortes internos.
Un corte situado entre grupos admite la frontera correspondiente.
Toda ventana queda estrictamente entre cero y $W$. Esto prueba la inclusión.

## Las dos proyecciones verticales

Las filas con cortes todavía contienen a $M,N$. Siguen en extremos opuestos.
Para la pared $XZ$, midamos el corte de grupos con la coordenada $Z$.
La máxima anchura horizontal de una fila es $W-P_i-w_{\mathrm{último}}$.
Por tanto alcanza un corte en $[P_i,P_i+w_{\mathrm{último}}]$.
Para la pared $YZ$ alcanza otro en $[P_i,P_i+w_{\mathrm{primero}}]$.
Basta así ordenar los grupos de los dos emparejamientos restantes.
Sus márgenes son $M,N$, intercambiables invirtiendo la orientación de $\pi$ y su pared.

## Comparaciones enteras para todos los pesos

Para $n$ puntos usamos etiquetas $0,\ldots,n-1$ en orden de peso creciente.
Cada emparejamiento se completa formalmente hasta cubrirlos todos.
Separar después las parejas virtuales únicamente agrega cortes.
Si faltan puntos, se agregan puntos de peso cero.
La [especialización de cajas](EXTENDER_TRES_RECTAS.md) justifica su eliminación.
También pueden usarse directamente listas con ceros y descartar cajas vacías.

Para subconjuntos $S,T$, escribamos $S\preceq T$ cuando todas las colas contienen más etiquetas en $T$.
Se admite igualdad para cada cola.
Esto equivale a $w(S)\le w(T)$ para todo vector de pesos no decrecientes.
En efecto, cada peso es la suma de sus incrementos iniciales no negativos.
Los coeficientes de cada incremento cuentan precisamente las etiquetas de su cola.

Sea $S_i$ el prefijo eliminado en una fila con corte.
Un margen $D$, etiquetado por uno de los dos mayores, sigue fuera de $S_i$.
Por tanto basta un prefijo propio de grupos $U$ cumpliendo
$$ S_i\preceq U\preceq S_i\cup\{D\}. $$
Para cada $\tau$ y cada emparejamiento, se verifica esta condición para todas las filas.
El programa principal avanza sobre subconjuntos de parejas.
Cada nuevo corte cubre el siguiente tramo consecutivo de filas compatibles.
Para cada subconjunto conserva el prefijo de filas más largo alcanzado.
Un prefijo más largo siempre sirve ante cualquier continuación del mismo subconjunto.
La segunda implementación recorre directamente todas las permutaciones de las parejas.

Hay 105 emparejamientos perfectos sobre ocho etiquetas.
Para cada par de ellos existe un orden de eliminación y una asignación de márgenes válida.
El primer programa comprobó los 11.025 pares ordenados.
Quedaron 103 orientaciones fijas pendientes. Su orientación inversa siempre sirve.
También realizó una comprobación directa de las 197.805 ternas sin pareja mayor común.
El revisor verificó independientemente esas 197.805 ternas.

Con diez etiquetas hay 945 emparejamientos, 893.025 pares ordenados y 5.040 órdenes intermedios.
Se prueban las dos asignaciones de márgenes para cada par.
Quedan 6.227 pares con una orientación fija pendiente.
En todos funciona la orientación inversa.
Otro programa repitió todos los cálculos, enumerando los 120 órdenes de cada pared.
Así se cubre también todo emparejamiento horizontal permitido.
El control por incidencias reconstruyó el núcleo y el cubo en 144 espacios.
La [construcción cúbica](PAREDES_PONDERADAS.md) completa el ideal.

Para doce etiquetas hay 10.395 emparejamientos y 108.056.025 pares ordenados.
Agrupemos las diez eliminaciones en cinco parejas consecutivas.
Buscamos órdenes con la clase mayor de cada pareja primero, comenzando por $f$.
Hay $9!/2^4=22.680$ órdenes así.
Para $j=1,\ldots,5$ buscamos un prefijo de pared $U_j$ de exactamente $j$ grupos.
Exigimos
$$S_{2j}\preceq U_j\preceq S_{2j-1}\cup\{D\}.$$
Ese mismo corte satisface las ventanas de ambas filas, por inclusión de sus prefijos.
Sólo se necesita suficiencia de estas comparaciones.

El primer programa enumera las posibles uniones de cada emparejamiento.
Marca el subconjunto vacío como alcanzable, con ambos márgenes.
Una unión admisible es alcanzable si lo era alguna unión quitándole una pareja.
Existe un orden para el margen considerado exactamente cuando se alcanzan cinco parejas.
Para cada palabra se cruzan los emparejamientos compatibles con márgenes opuestos.
Después de 16.893 palabras, todos los pares quedaron cubiertos.
Otra implementación recorrió las 22.680 palabras y los 54.033.210 pares sin orientación.
Agrupó los requisitos equivalentes en 905 condiciones. Tampoco quedaron pares abiertos.
Estas enumeraciones son finitas y sus comparaciones valen para todos los pesos simultáneamente.

**Pareja mayor común.** Puede ocurrir que las tres completaciones emparejen $M,N$.
Ningún otro exterior puede estar entonces emparejado con alguno de ellos.
Así, al menos uno de esos puntos se reincorpora libremente tras quitar ambos.
El siguiente es libre o principal sobre la recta del primero con su centro.
El [lema de extensión centrada](../geometry/CAMINOS.md) admite ambos pasos.
Se procede inductivamente, completando con ceros cada instancia de tamaño menor.
Cada certificado cúbico tiene una coordenada centrada por el argumento de [seis exteriores](../local/TRES_CENTROS_SEIS_EXTERIORES.md).
Cada reincorporación conserva alguna coordenada centrada.
Con hasta dos exteriores se empieza con el producto de los tres centros.
Así queda cubierto también este caso para el teorema principal.
La prolongación simultánea de los tres lados se deduce directamente en los casos cúbicos.
[Prueba para los lados](EXTENDER_TRES_RECTAS.md)

[Control simbólico](pila_simbolica.cpp) · [Revisión para ocho](../local/rev_pila_ocho.cpp)
· [Revisión para diez](../local/rev_pila_diez.cpp) · [Control por incidencias](pila_por_incidencias.py)

[Enumeración para doce](sonda_doce_paredes.cpp) · [Revisión independiente](../local/rev_pila_doce.cpp)
