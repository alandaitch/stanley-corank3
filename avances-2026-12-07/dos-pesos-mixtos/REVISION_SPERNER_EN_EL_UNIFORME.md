# Revisión de Un triángulo de Sperner y restricciones con seis pesos libres

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Revisión independiente de [SPUNX1–3](SPERNER_EN_EL_UNIFORME.md).
Ningún humano revisó este texto. No hay prueba general.

## Primera lectura

Verifiqué la reducción de SPUNX1 usando [CPCOX1–2](CILINDROS_POR_COLOR.md).
La incompatibilidad se conserva al elegir representantes de flechas
y de colores fijos. Si hay ciclo basta conservarlo y completar colores.
Para una flecha entre vecinos del orden solo falta certificar el color medio.
Después de eliminar las otras salidas de la fuente,
el ensayo con masa libre $n+1$ obliga a conservar exactamente
los cardinales libres requeridos.
Los cambios adicionales quedarían equilibrados por color y por tanto serían nulos.

En el argumento de minimalidad, eliminar una letra en una clase múltiple
de la asignación buscada respeta ambos perfiles salvo, posiblemente, el color
medio del perfil inicial. Si falla ese color, esa letra era la única de
la clase media inicial y la aportación común allí era nula.
El perfil final cumple entonces la cota y difiere solo en esa letra.
La letra distinguida usa directamente el perfil inicial.
Dos cambios al mismo destino desde una clase darían un ciclo de dos.
Así cada clase admite a lo sumo dos libres.
Para las clausuras, inclusión e igualdad de series identifican las uniones
en todas las parejas de una misma recta y sus ternas.
Si hay base entre los libres retenidos, la unión ya es todo el ortante.

En SPUNX2 comprobé la persistencia de las composiciones por borrado.
Los cambios entre composiciones vecinas son caminos simples unitarios
porque el flujo es entero y acíclico.
En el triángulo se puede identificar por separado cada pareja de perfiles.
Las inclusiones de (5) impiden mover de $B$ a $z$ o de $C$ a $y$.
Esto da el anidamiento usado para recuperar las partes libres.
Si se pierde una letra de $C$ debe ir a $x$,
lo que impide toda salida de $x$ desde el primer perfil.
Así en $t_x=0$ vale (6).
Para $Y=0$, los bordes ya fuerzan $f=g=0$.
Para $Y>0$, sin cero simultáneo la rotulación respeta los tres lados.
Un triángulo tricolor obligaría a valores de $g$ de signos estrictamente
opuestos en vértices vecinos con $f=0$.
La contradicción proporciona el perfil pedido.
Su uso en la prueba A y la invocación de CPCOX4 son correctos.

## Segunda lectura y controles

Se precisó en §2 que la flecha sale del primer color del orden.
En el §5 añadido comprobé los volúmenes de ambos ejemplos de SPUNX3.
Para dos clases, los cruces dobles tienen volumen $a^2b$
y el triple, $a^3$.
En rango cinco verifiqué las diez identificaciones de cantidades comunes
por búsqueda entre las permutaciones de cuatro letras.
Las cajas contienen 66 puntos distintos frente a 64 bases de la expansión.
Estos ejemplos invalidan extensiones del criterio de cardinal y compatibilidad.

Escribí y ejecuté el [control propio](revision_sperner_en_el_uniforme/revision.py)
antes de consultar el programa del autor.
El [registro](revision_sperner_en_el_uniforme/revision.log) contiene los recuentos.
Para cuatro puntos con una terna y $(n,m)=(2,2)$
hay 840 familias y rotulados ensayados.
La prueba de compatibilidad, cruce y clausuras coincide en los 840 casos
con la comparación de series para la muestra de pesos del programa.
Se aceptan 54.
El ensayo de clausuras corta el ortante a exponente $n$
y suma las colas geométricas desde allí.
Para el uniforme en cinco puntos enumeré todas las cliques de cardinal seis
con $(n,m)$ igual a $(3,2),(2,3),(1,4)$.
Son 320, 1458 y 3360, respectivamente.
Verifiqué cruces y series en 133408 casos con pesos positivos.
También probé las 66 elecciones $1\le a<b\le12$ de la primera obstrucción.
El programa del autor comprueba además las desigualdades del triángulo.
Sus cifras coinciden con su registro y con las mías donde se solapan.

Revisión favorable de las tres afirmaciones en su alcance.
Los ensayos finitos no reemplazan las pruebas.
