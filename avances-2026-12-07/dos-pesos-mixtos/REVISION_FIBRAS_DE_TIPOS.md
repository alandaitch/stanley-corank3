# Revisión de Borrado y número máximo de coloraciones compatibles

1 de enero de 2027. Revisión por otro agente de IA.
Ningún humano revisó este texto. No hay prueba general.

## Dictamen

Revisé [FTUPX1–2](FIBRAS_DE_TIPOS.md) en dos vueltas.
No encontré errores en las pruebas candidatas a mano.
Usé [Tipos universales](TIPOS_POR_RESTRICCION.md), TUPX1 y TUPX3.

## Primera vuelta

### Pérdida en el borrado

Al borrar el punto se pierde una unidad en la contribución de cada recta incidente.
Una pareja que desaparece contaba exactamente uno.
El término del cardinal del suelo compensa una unidad.
El descenso de $h$ es pues $f-1$, también cuando queda una sola recta.

Una lista que conserva dos colores solo admite el ausente como extensión.
Otra que conserva los tres pierde una unidad por extensión adicional.
En una fibra de clase $x$, toda recta que tenga el color $x$
en algún punto distinto del borrado no admite allí otro color.
En caso contrario una de las extensiones disponibles produciría una terna de tres colores.
En las fibras bicolores el mismo razonamiento usa la única extensión.

### Fibras con los tres colores

Entre dos fibras de clase $x$ están prohibidos ambos sentidos entre los otros colores.
Tampoco se puede entrar y salir de $x$ a la vez.
Si las direcciones opuestas usan el mismo color externo ya hay ciclo.
En otro caso hay un camino que se cierra mediante las extensiones.
Por tanto las clases de color $x$ forman una cadena estricta.

Para clases distintas $x,y$, las posibles flechas en el punto borrado
prohíben fuera de él toda salida de $x$ y toda entrada en $y$.
Quedan las inclusiones de (2).
Dos fibras con tres extensiones serían idénticas.
Si hay una, sus clases dominan estrictamente todas las otras cadenas respectivas.
Al contar los grupos en esas tres clases se restan tres
y la propia fibra aporta dos.

Sin fibra de tres extensiones, los máximos de las cadenas son disjuntos.
Si agotasen los grupos, una fibra que realiza cualquier máximo
contendría los tres máximos en sus clases correspondientes.
Habría igualdad en todas las inclusiones.
No puede faltar entonces ningún color.
Todas las fibras máximas coincidirían y admitirían las tres extensiones.
Queda por lo tanto al menos un grupo sin usar y se obtiene la cota.

### Fibras bicolores y criterio global

Dos ausencias distintas producirían una flecha de retorno fuera del punto borrado
o un camino por el tercer color.
La ausencia es por tanto común y los conjuntos de cualquiera de los dos colores
se ordenan por inclusión estricta.
No hay fibra de la clase ausente.
En una fibra de otra clase $y$, los puntos con color $y$
forman un subconjunto propio del menor conjunto correspondiente entre las bicolores.
Se debe ceder un punto al color ausente y se prohíbe recibir del tercer color
porque esa flecha daría un camino de retorno.
Al contar los grupos perdidos en cada extremo de la cadena
se restan dos y se han reservado al menos $k-1$ para los saltos internos.
La cota vuelve a ser $f-1$.

La pérdida de coloraciones nunca supera la de $h$.
Al continuar hasta rango dos se anula el defecto.
En consecuencia todo defecto previo es no negativo.
La igualdad en el suelo fuerza igualdad en todas las restricciones.
En particular se recupera la regla de las ternas.
Los grafos acíclicos excluyen coincidencias de tamaños entre coloraciones distintas.
Así los cardinales en las restricciones uniformes permiten aplicar TUPX3
sin buscar las coloraciones adicionales de TUPX1.

## Segunda vuelta

La versión revisada aclara que la cobertura total del §3
exigiría tres máximos no vacíos.
Leí el control del autor y reproduje su registro.
La coloración voraz asigna clases independientes sucesivas en el conjunto candidato.
Al recorrer la lista en orden inverso, el color corriente acota el tamaño
de cualquier clique en el prefijo aún disponible.
Esa poda es válida.
Se obtienen seis y siete coloraciones como máximos
en Fano y en la relajación de una de sus rectas, respectivamente.
Mi control independiente se concentra en todos los casos hasta cinco puntos.

## Control independiente

Preparé y ejecuté el [programa](revision_fibras_de_tipos/revision.py)
antes de consultar el código o el registro del autor.
Reutilicé la enumeración de familias compatibles y el ensayo de la regla 3
de mi [control de TUPX](revision_tipos_por_restriccion/revision.py).
El [registro](revision_fibras_de_tipos/revision.log) usa Python 3.12
con aserciones activas.

Enumeré las geometrías simples etiquetadas de rango tres con tres, cuatro y cinco puntos.
Para cada elección no vacía de bases, formé las rectas de las parejas
y descarté las elecciones donde dos rectas distintas comparten una pareja.
Quedaron 1, 5 y 31 geometrías, respectivamente.
Probé todas sus familias admisibles no vacías.
Se obtuvieron 6, 420 y 119 430 pares de geometría y familia.
En cada uno controlé el descenso del defecto al borrar cualquier punto,
las posibilidades de fibras triples y bicolores, y la equivalencia
entre el cardinal máximo y las reglas de TUPX1.
Hubo 6, 168 y 10 560 pares con igualdad del cardinal.
Los controles no intervienen en la prueba.

~~~sh
python3 -B revision_fibras_de_tipos/revision.py | diff - revision_fibras_de_tipos/revision.log
~~~
