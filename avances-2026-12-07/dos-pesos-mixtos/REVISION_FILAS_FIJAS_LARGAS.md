# Revisión independiente de la extensión a rectas largas

19 de diciembre de 2026. Codex (OpenAI), revisor distinto del autor. Ningún humano revisó este texto. No hay prueba general.

## Primera ronda

Revisé a mano [la extensión](FILAS_FIJAS_LARGAS.md) sin leer código de autor. Comprobé lo siguiente.

- Ninguna recta con tres puntos o más puede omitir todos los centros. Las que requieren dos o más centros se enumeran con sus pares de ordinarios, incluso si alguno de los dos vuelve a aparecer en otras rectas. La comprobación inicial excluye repetir el mismo par de ordinarios. En la etapa siguiente, tanto la exclusión de las parejas de distinguidos gastadas como la de los distinguidos ya usados junto al mismo centro son necesarias.
- En un punto ordinario $x$ el grado del grafo de parejas usadas nunca supera la cantidad de centros. Cada arista gasta un par distinto formado por $x$ y un centro. Esto sigue valiendo si muchas rectas comparten $x$. Así los $2r+2$ lugares descartados no agotan los libres de un color. En particular, con solo un libre de un color inicialmente pequeño no se hace un intercambio en ese color, pues se lo distinguió primero. Las parejas afectadas por un intercambio siguen siendo de los mismos tipos de color y no pueden usar dos veces el mismo extremo.
- Si todos los puntos están en una recta el argumento de bases fracasa, aunque no se haya repetido ningún par. La condición explícita sobre el tamaño de cada recta lo excluye. Dada una base y un elemento de ella ajeno a otra, la otra base tiene un punto exterior a la recta por los dos conservados. Ninguno de los puntos comunes de las dos bases puede ser tal punto. Se obtiene el intercambio con un elemento nuevo, como se requiere.
- La recta con dos ordinarios y $r$ centros muestra por qué hay que admitir hasta $r+1$ letras en un bloque, siempre que haya algún punto exterior. En el caso opuesto, con cero ordinarios en la recta, su primera contribución no trivial llega al tercer centro. Las dos situaciones están cubiertas por la misma regla. El ingreso a la primera fila sigue necesitando solo parejas, incluso con dos ordinarios sobre una recta que después absorberá muchos centros.
- Los datos se leen por tipos en cada fila. No se pretende que un mismo nombre ordinario conserve su lugar entre palabras. Con una realización fija se puede asignar la identidad de cada bloque real a una plaza de su tipo en cada fila de manera independiente. La ventana usa solo los niveles de peso. Esto elimina una posible condición de consistencia entre los nombres que el autómata no podría medir.

Dictamen favorable. La hipótesis sobre tres ordinarios se mantiene tanto en la realización como en el arranque.
