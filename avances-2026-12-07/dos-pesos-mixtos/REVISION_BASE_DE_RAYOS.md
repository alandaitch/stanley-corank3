# Revisión independiente de Base de rayos

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera vuelta a mano

Revisé [Dos y tres proyecciones para una unión de rayos](BASE_DE_RAYOS.md).
Cada recta fuera del haz corta una vez a cada rayo.
Las rectas de la restricción tienen longitudes $q$ y $b$ con las multiplicidades indicadas.
Las dos contribuciones se suman también cuando $q=b$.
La proyección $xz$ resulta de la altura disponible $kb$ en cada bloque completo.
Para la proyección $xy$ hace falta $z\ge b-u$.
Ese mínimo se respeta tanto con período inicial como con intervalo adicional inicial.

Cada período aporta dos veces cada altura entre uno y $b-1$ al sumar sus columnas.
Los intervalos adicionales dan $b$ copias de cada altura entre uno y $q-1$.
Las reservas diagonales completan las multiplicidades de la nota.
La primera columna tiene como único extremo del período su borde superior.
El corte interior de la columna siguiente está una unidad por debajo de ese borde.
Los siguientes cortes interiores también descienden una unidad.
Entre bloques consecutivos los períodos extremos no tienen cortes interiores.
En el cambio de orden del intervalo adicional se parte de $k=b-1$.
El comienzo del bloque siguiente usa primero el período de altura $b-1$.
El segundo extremo queda exactamente una unidad más abajo que el segundo extremo previo.
El final diagonal de cualquier columna tiene etiqueta máxima.
También vale para $b=2$, donde no hay período con corte interior.

### Primer bloque modificado

Bajo la divisibilidad pedida la altura inicial y cada módulo son múltiplos de $b$.
Por tanto basta verificar residuos dentro de un módulo.
Las diagonales dejan distancia a lo sumo $u$.
El extremo adicional interno de índice $t<u$ deja distancia $t$ y los otros dejan cero.
Esto verifica la proyección $yz$.
El cambio de fórmula entre columnas $t$ y $t+1$ usa una diagonal anterior.
Así no produce un salto prohibido.

Verifiqué el reparto por parejas de intervalos de suma $b$.
Para $u<b$ se emparejan primero los dos intervalos extremos de la columna.
Aportan una pareja de índice $u$.
Los $u-1$ espacios siguientes al comienzo usan índices $u-1,u-2,\ldots,1$.
Los otros $b-1-u$ espacios usan índice $u$.
En la última columna los índices son $b-1,\ldots,1$.
Así cada índice $r$ ocurre $2(b-r)$ veces en el módulo.
Cada altura entre uno y $b-1$ aparece exactamente $2b$ veces.
Esto incluye la altura media para $b$ par, con dos copias por pareja media.

La última columna contiene todos los múltiplos de $b-1$ dentro de cada módulo.
El módulo tiene altura $b(b-1)$.
Tras la altura inicial $k$, la columna contiene cada extremo $k+j(b-1)$ del esquema original.
Por tanto conserva el contacto con el bloque siguiente.
Esto cubre también $k=b$.

## 2. Control independiente

Escribí el [programa](revision_base_de_rayos/control.py) antes de consultar el código del autor.
El [registro](revision_base_de_rayos/control.log) usa Python 3.12 y NumPy.
Estos datos no intervienen en la prueba.

Para el bloque especial generé las longitudes directamente desde las parejas ordenadas.
Comprobé todos los contactos entre celdas y conté las alturas.
Para las proyecciones usé la suma de cocientes enteros en exponentes ordinarios.
Calculé además la altura de cada columna del ideal sobre $yz$ para verificar las series.
El numerador esperado se obtiene de las dos longitudes de rectas y sus multiplicidades.

Recorrí los parámetros $3\le q\le30$, $2\le b\le q$.
Añadí el primer bloque modificado siempre que $b$ dividiera $q-1$.
Fueron 508 casos, de los cuales 74 usaron las tres proyecciones.
Verifiqué los numeradores para $q\le14$ y las dos variantes de $(19,6)$.
Son 116 cálculos de series.
Para $(19,6)$ con tres proyecciones obtuve 1800 sitios y 227430 monomios.
Las identidades numéricas no presuponen existencia de planos en cada orden ensayado.

## 3. Segunda vuelta

Releí el texto y verifiqué su programa.
El caso adicional de serie para $(19,6)$ del autor corresponde a las tres proyecciones.
Reproduje ambos registros sin diferencias.
No quedan objeciones.
