# Revisión independiente de la clase pesada impar y menor

19 de diciembre de 2026. **Codex (OpenAI), IA. Ningún humano revisó este texto.**

## Ronda 1

Dictamen favorable para DESFASE_B_MENOR.md. No leí programas ni registros del autor. En el [control independiente](rev_desfases.py) y su [registro](rev_desfases.log) hay 61 comparaciones específicas de esta versión, además de los terminales, ordinarios y entradas compartidos con DESFASE_B. Se ejecuta con Python 3 sin argumentos. Se comprueban ambos signos cuando se piden, con puras abiertas al partir, cerradas al llegar, y las ventajas acumuladas en las dos coordenadas.

### Inventarios y entrada

La separación en dos grupos es válida por la imparidad de la base. Se pueden dejar las parejas excedentes de $C$ como cola después de las listas de centros. Al quedar $2n+2$ letras $C$ y $2n+1$ letras $B$ no disminuye la capacidad de mixtas, incluso con una reserva $C$. Las puras adicionales de la cola compensan exactamente la reducción por pares. Los parámetros inferiores se calculan sin eliminar esas letras.

En el primer grupo $s\le2n+1$ y los $n$ ordinarios cubren todos los valores mediante $CCB$ o $CX$. La cota $k\le b-1=2n$ no necesita la existencia de una mixta superior. Con $k>0$ se tiene $n\ge1$ y $u\le n-1$ para las dos paridades. La palabra inferior especial ocupa el índice $v+1$. Si $u>v$, las posiciones siguientes que todavía necesitan $XX$ están después de $T_C$ y llegan a $SL$ con ventaja $\beta$. El contacto se conserva en $XC$ para $k$ impar. Para $k$ par las palabras de la entrada no dejan suelta de $C$. La suma de mixtas es $1+2u+1$ en el caso par y $1+2u$ en el impar. La rama $k=0$ no necesita contacto.

El segundo grupo reserva $B$ y por ello $s\le2n$. Si $n\ge1$, los $n-1$ ordinarios más el terminal de tres letras $B$ alcanzan el inventario, incluso para $i=2$ cuando todos están activos. El $S$ que se coloca antes de los ordinarios en la primera rama es común a las filas del grupo y se puede abrir. Las tablas de ambas ramas mantienen los máximos de puras restantes, con los signos correspondientes al cambio en el máximo y sin necesidad de escoger un segundo terminal distinto si nunca se alcanza el índice 2.

### Enlace y casos límite

Para $n\ge2$ y $d\ge a$, la primera posición activa antigua exige que la primera nueva también se active, lo cual se sigue de $d\ge a\ge1$ en ese caso. El último ordinario viejo está inactivo porque $a\le d\le n-1$. En las $n-2$ posiciones intermedias se puede contener a las $\max(a-1,0)$ anteriores en las $\max(d-1,0)$ nuevas. El paso inicial deja desfase $(-1,-1)$, correspondiente a una $B$ menos, y la ganancia local final de esa letra queda dentro del signo negativo global.

Para $n\ge2$ y $d<a$, se dispone de $\min(a,n-2)$ activas anteriores en el medio y la primera nueva puede aportar una más. Esto alcanza aun con $d=n-1$, pues en ese extremo $a=n$. La primera comparación gana una $B$ y las demás tienen signo local negativo. Las dos últimas posiciones viejas sirven a los terminales 0 y 1 en las cuatro combinaciones. El índice 2 exige $d=n-1$ y por tanto las dos últimas antiguas son $XX$. Se verifica el paso a $XXSB$. Las dos reglas de enlace admiten $n=2$, con parte intermedia vacía.

En $n=1$ se verifican directamente las doce posibilidades del enlace $PZ$ al terminal nuevo con signo positivo. En $n=0$, $b=1$, $k=0$ y no hay ordinarios. El término $SB$ recibe ambos terminales del primer grupo con ambos signos, reserva la única $B$ y no admite ni necesita mixtas. La cola fija de $C$ sigue funcionando sin cambiar ningún empalme. La bajada y la prueba de serie y pureza se mantienen. No encontré objeciones.
