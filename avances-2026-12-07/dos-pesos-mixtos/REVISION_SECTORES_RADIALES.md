# Revisión independiente de la inserción por tres sectores

26 de diciembre de 2026. Segunda lectura por Codex (OpenAI).

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera lectura

Leí [Sectores radiales](SECTORES_RADIALES.md) y completé un control propio antes de consultar el programa del autor.
Las pruebas de las identidades y de los criterios son candidatas a mano.

**Erosión.**
Un punto exterior tiene un déficit que puede conservar al aumentar la coordenada ganadora.
En efecto, un único déficit no gana.
Si hay varios, al menos uno queda intacto.
Se puede subir así hasta el último grado sin cambiar de etiqueta.

Dentro del conjunto de múltiplos exteriores de grado fijo, la familia que conserva un déficit dado es conexa por transferencias unitarias.
Se puede concentrar toda la masa adicional en otra coordenada.
Con dos déficits se puede concentrar en el tercer eje, de modo que las familias se cortan de dos en dos.
En cambio, dos etiquetas distintas de la fuente obligan a una diferencia estricta favorable a alguno de los dos índices, por el desempate fijo.
Después de desplazar, las imágenes difieren en al menos $a+1$ en alguna coordenada.
Por ello los múltiplos exteriores de un ausente exterior nuevo en el último grado proceden todos de un mismo sector.

Al recuperar el punto anterior importa que su coordenada ganadora ya no sea deficiente.
Se conserva una coordenada deficiente del nuevo punto y también su coordenada ganadora al escoger un múltiplo superior.
En tres variables queda un eje para toda la masa adicional.
En el grado $d$ el máximo de las diferencias con $\alpha$ es no negativo.
Por tanto al quitar el desplazamiento en la coordenada elegida se queda al menos en la coordenada correspondiente de $\alpha$.
Se obtiene la biyección de conos exteriores usada en (2).
En sentido inverso, un múltiplo exterior del punto desplazado sigue fuera del cono central al quitar el desplazamiento.

**Coherencia.**
Si dos vecinos son múltiplos exteriores de un ausente, su mínimo común coordenada a coordenada es un ausente exterior en el penúltimo grado.
Así la comprobación local alcanza todos los grados menores por conexión.
Al comparar los perfiles no hay compensación posible porque (2) solo puede omitir imágenes de ausentes exteriores.
El incremento de la cantidad de múltiplos de $\alpha$ en el grado $l$ es $(l+1-s)_+$.
Esto coincide con el déficit de la escalera de rango dos de un rayo de masa $r$ y $s$ rayos unitarios.

## 2. Segunda lectura y condición de inflado

Comprobé los §§4 y 5 con el criterio local y las tres posiciones que propuse al autor.
Para la necesidad de (3), si un maximal $t$ de $J$ satisface $\psi(t)\ge\psi(v)$ sin dominar a $v$, la coordenada deficiente debe ser la etiqueta $j$ de $t$.
El punto $v-e_j$ se obtiene bajando coordenadas distintas de $j$.
Por monotonía conserva la etiqueta $j$, al igual que $v$.
Esto contradice la comparación en $j$.
Para la suficiencia basta que, desde cada ausente exterior previo rellenado en $J$, se pueda subir un paso más manteniendo la etiqueta al llegar a grado $d+1$.
El paso de un grado inferior a $d$ se obtiene por coherencia.

En la prueba de las tres posiciones, cuando subir por $j$ cambia la etiqueta de $i$ a $j$, ese sucesor no puede ser imagen.
Subir por el tercer eje deficiente $k$ conserva la etiqueta $i$ y tampoco da imagen.
Restar después $e_i$ deja a $j$ por delante de $i$ según la misma comparación y prioridad que en el cambio original.
Por tanto el fallo requiere que el sucesor por $k$ sea central.
Esto impone déficit uno y determina las dos diferencias restantes según la paridad.

En el [teorema de inflado tropical](../../avances-2026-11-29/general/RESULTADO.md), §2, la serie necesaria en la recta tropical se computa mediante el complemento de la imagen en cada grado.
Los ausentes exteriores de $J$ se encuentran en la imagen.
Los centrales que no son imágenes suman $(l+1-s)_+$.
Se obtiene la serie de la contracción hasta $d+1$.
El desplazamiento de ausentes de tamaño arbitrario en (2) y el inflado de los máximos de $J$ intervienen en argumentos distintos.

### Ejemplo con coherencia y fallo de inflado

Tome dos ternas simples que se cortan en un punto, sin más rectas largas.
Así $D=5$, $r=3$, $s=d=2$.
El perfil previo es $(1,3,4)$.
En grado dos deje ausentes exactamente
$$
                   \alpha=(0,1,1),\qquad v=(1,1,0).
$$
Todos los monomios de grado uno se conservan.
Elija la prioridad $y,x,z$.
Hay coherencia porque no hay ausentes de grado uno.
Prolongue la primera terna por un punto nuevo, con los demás rayos unitarios.

Las diferencias en $v$ son $(1,0,-1)$, así que gana $x$.
El punto $v+e_x=\psi(v)$ falta en $J$ y $v+e_z$ es central.
El único maximal de $J$ sobre $v$ es $t=(1,2,0)$, que gana $y$.
Por tanto $\psi(t)=(1,3,0)$ no cubre $\psi(v)$.
En peso dos el inflado propuesto da $(1,3,5,6,6)$ y se necesita $(1,3,5,7,6)$.
Esto descarta esa elección del inflado.
El ejemplo conserva el certificado de la inserción de peso uno.

## 3. Control independiente

Ejecute el [programa](revision_sectores_radiales/revisar_sectores.py) con Python 3.10 o posterior y aserciones activas.
El [registro](revision_sectores_radiales/revisar_sectores.log) contiene los recuentos.

~~~sh
python3 -B revision_sectores_radiales/revisar_sectores.py
~~~

Para $0\le d\le3$ enumeré todas las firmas monótonas sobre el último grado, en total $3,10,32,96$, respectivamente.
Para cada $\alpha$ de grado a lo sumo $d$ usé las firmas que eligen $i$ solo si $t_i\ge\alpha_i$.
Con desplazamientos $1,2,4$ comparé, mediante máscaras de requisitos, todos los conos recuperados con los conos superiores de color único.
El color de un cono de color único se leyó directamente en su último grado.
También comprobé que cada cono de colores distintos contiene la obstrucción de algún ausente del penúltimo grado cuando todos los puntos de ese cono están ausentes.

Para $0\le d\le4$ usé los sectores de la nota con las seis prioridades, todos los $\alpha$ y todos los subconjuntos exteriores de ausentes superiores.
Se admitieron los subconjuntos extremos en las identidades de conjuntos.
Con un bit por elección calculé por separado los cierres por divisores, la prueba local y las posiciones prohibidas.
En grado cuatro se verificaron $1\,739\,334$ elecciones, de las que $826\,422$ eran coherentes.
Entre estas últimas se encontraron $392\,208$ fallos de (3).

Para dos rectas de tamaños $3\le r\le7$ y $3\le s'\le r+1$ con un punto común, elegí ausentes generados por $(s'-1,0,0)$ y $(0,r-1,0)$.
Verifiqué por las masas de las rectas y del punto nuevo la inserción en la primera recta, con pesos $1,2,3,5$.
También comprobé el ejemplo de fallo del §2.
Reproduje el registro propio y el del autor.
No quedan objeciones.
