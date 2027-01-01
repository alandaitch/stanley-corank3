# Revisión independiente de MT con muchas rectas

7 de diciembre de 2026. Codex (OpenAI), por pedido de Alan Daitch. Ningún humano revisó este texto.

## Dictamen

La prueba de [MT_RALO](MT_RALO.md) pasa la revisión teórica. No encontré una brecha. Revisé especialmente el desplazamiento total, el tope de los huecos, la constante seis de la primera oferta y su compensación en el descenso de T. También comprobé las dos ramas del presupuesto y la posibilidad de u₀=0. Esta revisión no incluye nuevas corridas numéricas.

## Costo y tope de la desambiguación

La asignación auxiliar del apartado 1 es válida. Al dejar fija la primera torre, la posición número z entre los enteros no ocupados es al menos z y a lo sumo z+h₁. Como los z de la segunda torre son distintos, sus destinos también lo son. Da una inyección admisible de costo a lo sumo h₁h₂. El intercambio que ordena las tareas por su valor inicial y ocupa la primera posición suficiente no aumenta la suma de destinos. El costo de la regla creciente queda, por tanto, bajo esa misma cota. No hace falta que la asignación auxiliar ya respete el tope: ese punto se prueba separadamente para la regla creciente.

La fórmula del mayor destino `max_x(x+n_x−1)` es correcta. Para cada x, si una torre contiene todo el segmento `1,…,x−1`, ya hay al menos x−1 saltos por debajo de x y quedan a lo sumo h−x+1. Si ninguna lo contiene, x queda después de los dos bloques iniciales de separación uno; dentro de `[x,M]` cada torre tiene separación al menos dos. Ambas alternativas dan un destino máximo de a lo sumo `max(h,M+1)≤k−J`. Así los destinos son huecos propios para J≥1, sin perder el costo h₁h₂.

El uso de dos tamaños máximos para describir el bloque inicial no presenta el caso de una única rama: cuando J≥1 cada centro separa los al menos H−1≥2 puntos exteriores de la remanente máxima. Hay, pues, al menos dos rayos por centro. El caso J=0 se trata antes y no requiere esta descripción.

## Por qué seis unidades alcanzan

Cuando u₀≤1, la afirmación `k−h−J=Ω(u)` sí se sigue de la hipótesis estricta. Si esa diferencia tuviera una subsucesión o(u), las tres rectas grandes cubrirían todos salvo o(u) puntos y W sería O(u). Las otras rectas admiten una pareja testigo entre grupos distintos o con un punto descubierto. Rectas distintas exigen parejas testigo distintas, de modo que la cuenta superior de b contradice (1). Esto justifica usar posteriormente todas las desigualdades con margen constante, sin una hipótesis adicional.

En `[M−5,M]` hay a lo sumo tres saltos de cada torre, por la separación dos. Si ambas tuvieran al menos dos, sus dos mayores saltos estarían en esa franja: `z₂≥M−5` y `z₁−z₂≤5`. La última diferencia cuenta exactamente los rayos con al menos dos puntos exteriores. Por eso cada unión tiene a lo sumo cinco rayos y al menos M−5 puntos. Las dos uniones se intersectan en a lo sumo 25 puntos y cada una corta la remanente máxima en a lo sumo cinco. Como ésta tiene al menos J+1 puntos exteriores,

```
k ≥ 2(M−5)+(J+1)−25−5−5 = 2M+J−44.
```

Con M=k−J−1 resultaría `k−J≤46`, en contradicción con el margen Ω(u). Luego hay a lo sumo cuatro saltos originales en esa franja.

Los saltos originales menores que M−5 se procesan primero. Aplicando la misma fórmula de máximo al segmento que termina en M−6, su mayor destino es a lo sumo M−5: en la alternativa del bloque se usa `h≤M−6`, válida eventualmente por el margen; en la otra se obtiene `(M−6)+1`. Sólo un destino de ese grupo puede alcanzar M−5. En consecuencia hay como máximo cinco huecos finales en `[M−5,k−1]=[k−J−6,k−1]`. El intervalo tiene J+6 enteros y deja al menos J+1 filas disponibles. Esto prueba `f_J≥k−J−6` incluso sin ninguna copia de k.

Si u₀≥2, el argumento da de hecho `f_J≥k−J+1`: hay J−1 longitudes estrictamente entre k−J y k, sin huecos, más al menos dos copias de k. Esta cota ligeramente más fuerte es la empleada correctamente en el apartado 4 para excluir una sola remanente aportante.

Los cargos regulares iniciales están limitados a los cinco huecos de esa franja, o a ninguno cuando u₀≥2. Como se retiran O(J) filas y J=O(u), el costo regular es O(u). El término entre las dos primeras ofertas aporta a lo sumo una unidad.

## Descenso con la oferta disminuida

El tratamiento de βᵢ=1 y βᵢ=2, para i≥2 que conserva demanda tras la primera ronda, cubre las excepciones necesarias. Para una recta sirve el margen `k−J=Ω(u)`. Para dos, la desigualdad del texto fuerza i acotado y que esas rectas cubran todos salvo O(1) puntos exteriores. Un rayo corta su unión en a lo sumo dos puntos cubiertos, de modo que `z₂(v)=Σ(g_j−2)^+=O(1)`. Los saltos con índice al menos dos y sus destinos son entonces O(1). Sólo pueden quedar dos huecos altos. Contando las u₀ copias de k se obtiene

```
U_i ≥ k−i−3+u₀,
E_i ≤ k+u₀−1−2i,
U_i−E_i ≥ i−2 ≥ 0.
```

Esto contradice que el nivel haya conservado demanda. Por tanto βᵢ≥3 en el caso donde se necesita compensar seis.

Para v=βᵢ≥3 y c rondas posteriores a la inicial con oferta menor que k, la cuenta de filas de RY da el lado izquierdo `c+(i+1)·binom(c,2)`. La primera oferta menor en hasta seis sólo agrega seis al otro miembro. En c=v−1, la diferencia es exactamente `i·binom(v,2)−6`. Es no negativa; el borde i=2,v=3 da igualdad, suficiente porque la desigualdad que se contradice es estricta. Así c≤v−2. Sumando la posible baja de la primera ronda, las diferencias residuales siguen siendo al menos uno. Las salidas y la validez de las cadenas quedan cubiertas por el argumento de asignación de RY, condicionado únicamente a disponer de filas al iniciar la ronda.

## Presupuesto y extremos

Si la primera ronda no termina, el nivel uno fue regular. Cada salida restante retira una sola fila. El argumento de pedidos crecientes limita su costo total por Jh, y el costo regular agrega O(u). La hipótesis (1), junto con e=b−O(W), deja `e*−V₁=Ω(u²)` después de pagar también la desambiguación.

Cuando W/u está acotado, las cotas de incidencias excluyen todos los niveles i≥ηu de la primera parte regular; el tratamiento separado de βᵢ=1 usa las ofertas ya comprobadas. Queda P=o(u). En una primera falla, el área libre es O(Pk)=o(u²). Hay O(u) obstáculos y cada uno recibe a lo sumo P cargos posteriores a la primera ronda. Los términos de las dos primeras ofertas suman O(u). La identidad de área da la contradicción sin exigir que las copias de k se hayan agotado; esto incluye el borde k=h+J con u₀≥2.

Cuando W/u tiende a infinito, k es asintótico a W y las primeras cinco rondas tienen filas y ofertas mayores que W/2. Las incidencias fuerzan P=o(u). Las diferencias de pedidos son al menos `W/(2K)−5`, que tiende a infinito. Cada destino de hueco se desplazó como máximo h, pues una cola de h tareas no puede desplazar una de ellas más de h−1 lugares. Así los huecos finales de una franja superior O(u) provienen de otra franja O(u). En ella cada torre tiene separación al menos W/(2K), por `z_i≤K(z_i−z_(i+1))`; hay o(u) huecos. La misma separación de los pedidos controla las reservas. Los costos de las cuatro rondas siguientes son o(u²), y el presupuesto diferido cierra dentro del margen inicial.

Con u₀=0 no hay ninguna fila k desde el principio; esto simplifica la exclusión de filas máximas en una eventual falla. La comparación del tablero con la capacidad real sigue valiendo. La condición M3 de MT se obtiene de las dos torres positivas, sin pedir capacidad remanente positiva en el último piso.

Finalmente, para J=0 la cota entera de capacidad del texto basta directamente con cadenas vacías. Los presupuestos no se usan en esa rama. La extensión al peso común independiente queda dentro del criterio MT del apartado 1 de MT_DENSO.
