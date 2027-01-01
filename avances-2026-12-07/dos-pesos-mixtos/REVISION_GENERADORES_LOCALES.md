# Revisión de Reconocimiento local de conjuntos generadores

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general de Stanley. Ningún humano revisó este texto.

## 1. Dictamen

Otra instancia del mismo modelo revisó [Generadores locales](GENERADORES_LOCALES.md).
Los errores de ambas instancias podrían coincidir.
La primera vuelta incluyó lectura matemática y un programa propio.
Terminé el control independiente antes de leer el programa y el registro del autor.

No hallé errores matemáticos en los §§1–4.
La prueba candidata es a mano.
La regla local controla reconocimientos de conjuntos.
No supone una colocación geométrica de cajas ni prueba la existencia universal de certificados.

## 2. Revisión de la prueba

**Infracción minimal.**
Si algún registro reconoce un conjunto, reconoce dentro de él una selección de un elemento por parte.
La regla sobre tamaño $r$ obliga a que esa selección sea una base.
Esto excluye cualquier infracción por reconocimiento de un conjunto no generador.
El argumento vale aunque haya lazos o puntos paralelos.

Si hay dos reconocimientos sobre un conjunto de tamaño $m>r$, cada registro tiene a lo sumo $r-1$ esenciales.
Para $m\ge 2r-1$ queda algún elemento no esencial para ambos.
Eliminarlo conserva el fallo por exceso.
Esto cubre también registros repetidos.

**Generador omitido.**
En un fallo minimal con $m\ge 2r$, quite sucesivamente cada elemento que no sea colazo de la restricción.
Hay al menos uno, pues solo puede haber $r$ colazos.
Para cada eliminación el registro correspondiente debe excluir del soporte el elemento eliminado.
Son registros distintos porque contienen los demás elementos del conjunto.
Cada colazo es esencial en todos esos reconocimientos.
En efecto, al quitarlo no queda un generador.

Si dos elementos no colazos quedaran fuera de las respectivas listas de esenciales cruzadas,
los dos registros reconocerían el conjunto sin ambos elementos.
Eso viola la regla independientemente del rango de ese conjunto menor.
Así los $|B|$ registros cubren los $\binom{|B|}{2}$ pares con a lo sumo $r-1-c$ esenciales disponibles cada uno.
La división por $|B|>0$ da $m\le2r-1-c$.
Es la contradicción buscada.

**Cinco puntos.**
En rango tres el mismo argumento de minimalidad excluye infracciones minimales mayores que cinco.
Si se verificó hasta cuatro, en tamaño cinco todavía son imposibles dos reconocimientos.
Para un conjunto omitido, la cuenta impone $c=0$ e igualdad en cada paso.
Cada registro tiene dos esenciales y cada pareja recibe una orientación.
Los grados de salida son dos.
La numeración del §3 fuerza el ciclo de cinco con flechas de pasos uno y dos.
Los cinco registros sobre las cuaternas cubren diez ternas distintas.
Como todas deben ser bases por la regla local, la restricción es uniforme.
Esto también verifica la construcción en sentido inverso.

## 3. Control independiente

El [programa](revision_generadores_locales/revisar_generadores.py) produjo el [registro](revision_generadores_locales/revisar_generadores.log).
Use Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B revision_generadores_locales/revisar_generadores.py
~~~

Se generaron los torneos sobre cinco vértices etiquetados.
Los 24 regulares coinciden exactamente con los obtenidos al cambiar etiquetas al torneo del §3.

Para las geometrías de rango tres se enumeraron todas las familias posibles de rectas largas.
Se agruparon mediante todas las permutaciones de puntos.
Resultaron cuatro órbitas sobre cinco puntos y nueve sobre seis.
Se contó una vez por representante y se multiplicó por el tamaño de la órbita.

Para cada umbral se codificó el conjunto de reconocimientos exigidos.
Cada registro que no reconoce ningún conjunto prohibido corresponde a una máscara.
Para un conjunto de pedidos pendientes, se eligió su último elemento en un orden fijo.
Solo se prueban las máscaras contenidas en los pedidos y que cubren ese elemento.
El programa memoriza cuántas terminaciones existen para cada resto.
Cada lista no ordenada se cuenta una vez, pues el elemento elegido exige un único registro.
Se contaron por separado el umbral local y la comprobación completa.

| Caso | Umbral | Listas locales | Completas |
|---|---:|---:|---:|
| 31 geometrías de cinco puntos | 4 | 2199 | 2175 |
| Uniforme de rango tres sobre seis puntos | 4 | 281574 | 255150 |
| 352 geometrías de seis puntos | 5 | 3435255 | 3435255 |
| Uniforme de rango dos sobre seis puntos | 3 | 945 | 945 |

Para cada representante de seis puntos en rango tres, el umbral cinco dio la cuenta completa.
Por inclusión de las familias de listas, los fallos al pasar desde cuatro aparecen en tamaño cinco.
Las comprobaciones finitas no intervienen en la demostración.

## 4. Segunda vuelta

El autor precisó en el §3 que se usa la prueba de minimalidad del §2.
Revisé esa aclaración.
Leí después el [programa del autor](control_generadores_locales.py) y repetí su ejecución.
A diferencia del control por órbitas, el autor recorre las soluciones de cada geometría etiquetada.
Se reprodujo el [registro](generadores_locales.log) y coincidieron todas las cuentas.
No quedaron objeciones pendientes.
