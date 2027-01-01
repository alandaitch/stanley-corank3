# Revisión de la transversal con varios cruces a la vez

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

Revisé [la demostración](TRANSVERSAL_SIMULTANEA.md) a mano. Es independiente de la redacción original. No hice una enumeración.

- Conservar la intersección de las rectas evita que su eliminación cambie el bloque inicial. Al borrar un centro binario solo pueden aparecer rectas de dos exteriores. No exigen ninguna parte ordinaria mayor que una unidad. Entre los centros que cruzan desde el segundo en adelante queda a lo sumo un centro binario o trivial. Los otros cobran su máximo a pares disjuntos de los $t$ puntos.
- En el paso de activación solo sube el extremo derecho del intervalo del centro. En los siguientes, mientras su valor puede bajar, el extremo izquierdo sube una unidad. Así el límite inferior $B_i$ de cada hueco nunca baja. El superior $A_{i-1}$ sube a lo sumo una unidad. La desigualdad entre ambos se deduce del retraso $h_{v_i}$. Esto también funciona con retraso cero.
- El testigo recortado en cada hueco queda en la misma posición local o una unidad a la izquierda. En posición global eso da un exceso de cero o $w$. El origen del tramo tiene una parte positiva antes. El último extremo nunca se necesita como testigo de un corte propio. Los valores positivos aparecen con sus multiplicidades y los pisos libres completan los ceros.
- Para $t>0$ las tandas cuestan a lo sumo $t+4(t-1)$. El cruce acaba a más tardar en $t+1+t(t-1)+1$ pasos adicionales. Hay margen incluso cuando solo se dispone de $K-1$ pisos. Para $t=0$ no hay ningún exceso que colocar. La salida de RT se aplica con todos los centros en la recta y ningún ordinario en ella.
- El último bloque doble de la primera reinserción comienza en el piso $2b-1$ si hay $b>0$ pares. Antes de llegar al piso $K$ la primera parte mide al menos $w$. El caso $b=0$ no requiere cota. La sucesión de contracciones se refina en el tramo exterior y la última parte crece.

Dictamen favorable. El resultado es suficiente. No se afirma que la cota cuadrática sea necesaria.
