# Revisión de Ensayo de Euler en cubos y rigidez de las orientaciones

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Revisión independiente de [EUCBX1–3](EULER_EN_CUBOS.md).
Ningún humano revisó este texto. No hay prueba general.

## Primera lectura

En EUCBX1 se usa [TTRGX2](TIPOS_EN_TODO_RANGO.md) para recuperar
los productos a partir de los vértices cuando rige la condición de Euler.
Revisé la suficiencia de las listas de tamaño máximo dos.

1. La proyección suma por cada producto conservado los signos de un símplice.
   Esta suma vale uno si hay al menos una letra de la fila borrada.
   De ahí la conservación de Euler en todas las listas restantes.
2. Si dos secciones tuvieran letras incomparables sobre $B$,
   las dos diagonales estarían presentes sobre cada cara de $B$.
   El sistema triangular para las contribuciones de cada cara
   fuerza contribución uno incluso en $B$.
   La ausencia de combinaciones cruzadas allí fuerza dos.
   Esto incluye el caso del producto sin filas restantes.
3. Para cada producto retenido, la intersección de los conjuntos
   de letras anidados es no vacía si cada conjunto lo es.
   Por tanto la proyección de la intersección coincide con
   la intersección de las proyecciones.
   La intersección original es inducida por vértices,
   así que conserva la característica al proyectar.
   Para la inducción solo se requiere Euler en cada sección y en cada pareja.
4. En una restricción mínima que falla, alguna fila tiene al menos tres letras.
   Tomarla como fila de índices garantiza las hipótesis anteriores.
   Al sumar los signos de las intersecciones se obtiene uno, contradicción.

En EUCBX2 los cuadrados prohibidos son invariantes por complementar los vértices.
Así tanto los presentes como los ausentes son conexos cuando ambos existen
y se excluyen los pares opuestos aislados y sus complementos.
Todo interior de cuadrado incompleto se comunica con un vértice ausente,
y las aristas entre ausentes comunican todos esos vértices.
Cada cuadrado completo da su propia región.
La cuenta de Euler en la frontera del cubo es correcta.

Para EUCBX3 la biyección con las bases impide repetir etiquetas
dentro de cualquier celda.
En un ciclo del grafo sobre cuatro puntos cada etiqueta tendría un solo color.
Cada pareja aparecería junta y por tanto tendría colores distintos.
Esto impide ciclos y el umbral global de aristas fuerza conexión local.
Si dos coloraciones superiores fueran incompatibles,
un ciclo de tres cambios o un intercambio con tercer color fijo
daría dos órdenes en una base.
En el caso restante, las dos transposiciones con color común
dan aristas disjuntas que no se pueden unir en el grafo local.
El uso final de [ICOLX2](INDEPENDENCIA_DE_COLORACIONES.md)
y de TTRGX1 requiere precisamente la compatibilidad así probada
y la cota inferior de celdas superiores.

## Segunda lectura y controles

Las precisiones en §§1.2 y 3 mantienen las pruebas.
La extensión mediante [ORDBX1](ORDEN_DE_LAS_BASES.md) es válida.
El mismo argumento excluye ciclos en cualquier rango,
pues $r+1$ etiquetas coexisten por parejas a lo largo de cada ciclo.
Por tanto el umbral de aristas da la condición local de ORDBX1
sin usar la cuenta de celdas superiores.
La afirmación directa de rango tres conserva su prueba independiente.

Mi [programa](revision_euler_en_cubos/revision.py) usa la transformada zeta
en el conjunto de vértices para contar las celdas con signo.
Comprobé todas las listas y las comparé con las de tamaño máximo dos.
En tres filas comparé además los patrones prohibidos.
El [registro](revision_euler_en_cubos/revision.log) incluye el vacío.

| Tamaños | Sistemas | Aceptados |
|---|---:|---:|
| 4, 3 | 4096 | 1066 |
| 2, 2, 2 | 256 | 128 |
| 3, 2, 2 | 4096 | 956 |
| 3, 3, 2 | 262144 | 14200 |
| 2, 2, 2, 2 | 65536 | 5530 |

También enumeré los órdenes con la primera base fija
en el uniforme de rango tres sobre cuatro puntos,
en cuatro puntos con una terna y en cinco con una recta de cuatro.
Entre 216, 36 y 7776 órdenes se alcanza el umbral de aristas
en 16, 3 y 12 casos respectivamente.
En cada uno comprobé el cardinal y la compatibilidad de las coloraciones
que respetan esos órdenes.
Después de este control consulté el programa y registro del autor.
Sus cifras coinciden en los casos comunes tras normalizar los órdenes.

Revisión favorable. Los cálculos no intervienen en las demostraciones.
