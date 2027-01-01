# Revisión del último pivote y los cortes del abanico

25 de diciembre de 2026. Revisión independiente por otra instancia de Codex.
No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Leí [Cortes del abanico](CORTES_DEL_ABANICO.md).
La distinción de sumas se usa para identificar un ancestro y excluir ciertos empates.
El recorte puede borrar cajas completas.
La prueba no usa propiedades de las celdas borradas.

### Unicidad de las etiquetas sin pivote

En un camino, la etiqueta presente en un sitio sobre cierto eje tiene dos posibilidades.
Si el camino excluye el grupo de ese eje, el origen siguiente ya lo incluye.
En caso contrario, el grupo conservado se subdivide o termina en una hoja.
Un sitio descendiente no puede recibir todo ese grupo en el mismo eje.
En efecto, el camino excluirá parte del grupo en otro eje o deberá repartirlo todavía.
Esto excluye la igualdad entre ancestro y descendiente para una etiqueta sin pivote.

Entre ramas separadas, la misma dicotomía distingue las etiquetas de los ejes de rayos.
En el eje del pivote los añadidos sin pivote provienen de conjuntos disjuntos.
Si el recorte deja una caja no vacía, sus ancestros también sobreviven.
El testigo de una cara inferior con origen positivo tiene exactamente la coordenada del origen.
La primera coordenada no puede adquirir ese valor por truncamiento porque el origen es menor.
Así la unicidad de la etiqueta identifica al último ancestro que incrementó ese eje.
Encadenando esos ancestros se obtienen ambas cotas transversales para toda la rama.

### Masa auxiliar

Al girar el pivote, el alcance de la caja distingue los dos casos.
Si falta altura, solo continúa la rama que incrementa $x$.
La masa auxiliar aumenta exactamente en el nuevo grupo excluido.
Refinar esa entrada al final conserva todos los cortes obtenidos.

Cuando la caja alcanza la sección, solo puede continuar la otra rama.
Si hay masa auxiliar, el límite transversal de esa rama exige revisar las dos orientaciones.
En la segunda se deduce $P\le m$ de la caja actual.
Entonces el nuevo límite $P-B$ no supera $m-B=A$.
La concatenación permite cubrir la caja porque $P\le A+\delta$.

Con pivote sobre $x$ y masa auxiliar positiva se obtiene $Y<P$.
Una rama queda limitada localmente por $Y$ en los dos ejes transversales.
No puede aparecer allí un primer giro porque su lado transversal mediría $P$.
Hasta ese giro el origen en $x$ seguiría siendo $\delta<P$.
Así se recupera toda una escalera sin entrada auxiliar.
La otra rama sí conserva esa entrada.
La concatenación desplaza la primera escalera una distancia adicional $\delta$.
El cierre por divisores cubre también el desplazamiento requerido.

### Último paso y caso de igualdad

El reemplazo del abanico usa que el certificado de eliminación se traslada entero.
La proyección necesaria y la nueva escalera se toman junto al mismo eje.
El argumento no justifica reemplazos independientes en nodos interiores.

Una esquina de grado $M-2$ en la sección obliga al alcance exacto $s_x=P$.
Cada caja puede aportar a lo sumo una esquina de ese grado.
Si hay $k-1$ esquinas se usan todas las cajas y todas cumplen esa igualdad.
La distinción de sumas identifica la etiqueta del pivote solo.
Esto prueba la necesidad de mantener su eje para obtener igualdad.

## Segunda vuelta

Revisé los §§5–6 finales y no encontré objeciones pendientes.
Escribí mi [programa independiente](revision_cortes_del_abanico/control.py) antes de consultar el del autor.
El [registro propio](revision_cortes_del_abanico/control.log) usa Python 3.12 con aserciones activas.

~~~sh
python3 -B revision_cortes_del_abanico/control.py
~~~

Tomé órdenes de hojas y todas las parentizaciones binarias de sus intervalos.
Elegí el eje del pivote en cada nodo interior salvo la raíz.
Comprobé disjunción y cobertura por áreas de las caras inferiores.
Para cada esquina en la sección calculé una máscara de todos los órdenes compatibles.
La intersección de máscaras da la prueba finita de contención.
Comparé también las áreas para detectar la igualdad.

Recuperé toda la tabla con los pesos de la nota.
Con cinco rayos aparecieron 272 160 casos y 187 680 recortes válidos.
En 177 600 casos válidos hubo inclusión estricta.
En 27 840 casos válidos apareció la masa auxiliar en la sección.
Finalmente leí el programa del autor y reproduje su registro sin diferencias.
