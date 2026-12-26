# Revisión independiente de Dos extremos de saltos

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
No hay prueba general. Ningún humano revisó este texto.

[Nota](DOS_EXTREMOS_DE_SALTOS.md), [programa propio](revision_dos_extremos_de_saltos/listas.py) y [registro](revision_dos_extremos_de_saltos/listas.log).

## Primera vuelta

Comprobé los dos criterios y sus aplicaciones.
En el primero se puede usar una sola tabla agregada para las dos comparaciones por mayorización.
La suma del tramo derecho es un estado porque se resta un estado de $r$.
Para un tope entero $t$, desde la primera aparición de $t+1$ o más ya no puede haber valores menores que $t$.
Esto da la fórmula exacta de los sufijos incluso si el hueco desciende.
El tope cero excluye huecos negativos.

## Generalización del segundo criterio

En la primera versión el segundo criterio trataba dos rectas individuales.
El autor lo amplió a dos listas por una estimación de los excesos del hueco.
Revisé nuevamente la argumentación completa y escribí otro programa para el enunciado ampliado.

- Una columna ordenada tiene frecuencias no crecientes porque sus entradas reúnen listas que empiezan en cero.
  Su prefijo incluido el índice $i$ tiene media a lo sumo la mitad del último valor.
  En el otro sentido la frecuencia de cada nivel completo de la columna reflejada es al menos la del anterior.
  Para los $j$ términos sin incluir la posición $j$, la media está acotada por debajo por $(A^*_j-1)/2$, también si faltan los términos finales de la meseta.
  Esto da ambas estimaciones de (2).
- Sumadas en una posición máxima, las dos cotas implican $2S\ge n\max d$ para $\rho\ge1$.
  En una columna, desde que aparecen saltos consecutivos, todos los niveles superiores tienen frecuencia uno.
  Así, entre dos posiciones activas no puede aparecer un déficit de más de una unidad respecto del umbral de actividad.
  La primera posición activa $i$ satisface $i\ge t+1$, suficiente para $(i-1)(t+1)\ge it$.
  Después de la última se usa $\rho\ge1$ en la otra estimación.
- La suma da $2W(t)+tv\le n(D-t)$ con $v=W(t)-W(t+1)$.
  Sustituí la cota superior de (4) en (3). La igualdad resulta de
  $(t+2)(D+1-t)-t(D-t-1)=2(D+1)$.
  La inducción empieza en $\lfloor D\rfloor$ porque las alturas son enteras.
- Para cada recta interior, de cada recta extrema se descuenta un punto, y la disjunción dentro de cada lista garantiza que quedan entre todas a lo sumo $n-l$ puntos por lista.
  Por tanto $D\ge l-1$.
  La comparación de los topes interiores por concavidad funciona sin redondear $D$.
  Para $\rho=0$ bastan las parejas y la fórmula $nt-t(t+1)$ hasta $t<L$.

El programa propio se escribió antes de leer el del autor para la nueva prueba.
Para $4\le n\le18$ genera particiones de $n$ en tamaños, incluidos los unos.
Se tomaron los 151 982 pares no ordenados con ambas listas no vacías después de omitir los unos y con $\rho\ge1$.
No se exige realización geométrica.
Se comprobaron las cotas de ambos extremos, la no negatividad y el máximo.
En los 1 527 428 topes enteros entre cero y $D$ se comprobaron (3) y (4).
En 76 298 pares el máximo del hueco supera en más de uno su valor final.
Estos datos no intervienen en la prueba.

## Segunda vuelta

Revisé el §5, incluida la variante con dos rayos en cada columna extrema.
La estimación final usa $p\ge7$ y $q\ge17$ como se indica allí.
Reproduje el registro de la versión ampliada del autor.
No hallé objeciones pendientes a las pruebas candidatas a mano.
