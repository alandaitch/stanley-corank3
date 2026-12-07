# Restricciones de rango tres y posiciones de peso cero

7 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Lema.** Si un matroide simple de rango tres admite una pila anidada de un eje para todo peso entero positivo, lo mismo vale para cada restricción suya de rango tres.

*Prueba.* Fijemos pesos enteros positivos en la restricción. Para cada entero `t ≥ 1` multipliquemos esos pesos por `t` y demos peso uno a cada punto que se quiere quitar. Hay un número finito de órdenes de borrado y de órdenes de clases. Por eso una misma pila funciona a lo largo de una sucesión con `t → ∞`. Dividamos los pesos por `t`. Las condiciones de [anidamiento, Lema 4](../RESULTADO.md) son homogéneas. Para cada corte, la existencia de testigo es una unión finita de condiciones cerradas. En el límite se conservan todas las condiciones y los puntos que se quieren quitar pesan cero.

**Depuración de una pila con ceros.** Conservamos los pivotes positivos en su orden. Cortamos la lista en cuanto los puntos positivos restantes sean colineales. Esto sucede a más tardar al final, pues el resto positivo final está contenido en el resto de la pila original. Mientras haya rango tres, cada clase de la contracción por un pivote positivo es la intersección de una clase antigua con los puntos positivos vivos, descartando los vacíos. Esto se deduce de que dos puntos son paralelos en esa contracción exactamente cuando forman una terna colineal con el pivote.

Sean dos etapas positivas consecutivas después de la depuración. Entre ellas sólo había pivotes de peso cero. Sea `M` la masa posterior al primer borrado y `d` el peso del segundo pivote. Un corte propio `b` de la segunda fila depurada es un corte formal antiguo. Al encadenar testigos hacia atrás, las ventanas suman `d`. Resulta un corte antiguo `c` en la primera fila con

```
0 < b ≤ c ≤ b+d < M.
```

Todo corte de valor interior sobrevive al descarte de clases vacías, aun si coincidían varios cortes formales. Luego `c` sirve en la primera fila depurada. Así queda una pila anidada de un eje. ∎

## Uso con los certificados

- **Anfitriones ausentes.** Completá cada recta de `R` sin anfitrión con un punto propio en `L`. Las rectas que comparten un anfitrión conservan su grupo. La geometría ampliada existe porque ningún par de puntos adquiere dos rectas. Los puntos agregados se quitarán por el lema.
- **Puntos libres.** Agregalos a la configuración completa antes de depurarla. Las pilas que borran sólo `R` o empiezan por un punto de `L` admiten esos puntos por [E2, §2](../avances-2026-11-30/herramientas/RESULTADO_2.md), también con la clase de `L` en el interior. En particular, si se borra un primer pivote de peso cero no se vuelve a exigir la hipótesis de E2 a la pila reducida. Basta aplicar E2 a cada vector positivo de la sucesión antes del límite.
- **Menos de cinco puntos exteriores.** Agregá puntos generales hasta tener cinco. Cada par que contiene un punto agregado determina una recta de dos puntos. Se conserva el rango tres. Para `R` sin ternas se llega a `gp5`. Con una terna y hasta cuatro puntos exteriores se llega a `c3a`, salvo si hay cuatro colineales, en cuyo caso se llega a `c4`. Aplicá el lema para volver a la configuración original.
- **Pilas de recta fija.** Si una pila de recta fija vale para todo peso de los anfitriones de una configuración completa bajo la cota de RLω, se pueden eliminar anfitriones tomando peso cero. Para esta aplicación se escala por `t` y se asigna uno a los anfitriones a quitar. Se cumple la cota para todo `t ≥ 1`. La posición de un anfitrión eliminado da un lugar virtual común a sus rectas. Si se requiere un lugar distinto por cada recta, se ordenan juntos en cualquier orden, pues en cada etapa sólo una puede llevar ficha. Se mantiene una recta con al menos dos puntos.

La parte de anidamiento de este argumento fue revisada por otra instancia de Codex. El [informe de revisión](revision/INFORME.md) la expresa también como inclusión de cajas.
