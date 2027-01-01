# Revisión de intervalos y recortes de planos proyectivos

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Revisión matemática

Revisé [Intervalos del plano](INTERVALOS_DEL_PLANO.md) en dos vueltas.
La afirmación (2) implica ambas obstrucciones del §1.
El ejemplo del §6 distingue correctamente la monotonía por contactos de las condiciones sobre las palabras.
No encontré objeciones.

**Lectura inversa.**
Al permutar letras dentro de un tramo no cambia ninguna comparación entre una vertical y una horizontal.
En cada separación solo cambian esas comparaciones entre los dos grupos del paso.
Esto prueba el invariante de intersecciones de cada recta.
El conjunto $T$ es el de los intervalos activos en el vértice del recorte directo.
Ese vértice tiene etiqueta $n-w(T)$.
Las etiquetas no aumentan en la lectura directa por el máximo actual de las esquinas y por inclusión del tablero residual.
En la lectura inversa resulta el sentido de las desigualdades usado en la nota.

**Primera separación de afines.**
El corte está en todos los intervalos afines.
Un punto del infinito ligado todavía a un afín de cada grupo debe estar en el corte por el orden de las letras.
Eso da también el caso de la dirección propia en (3).
Un parcial ligado aún a la fila $F$ de su dirección sería parte del bloque que se separa, estaría en el corte y se cortaría con todos los afines.
En otra dirección las $j$ intersecciones con la fila original de $F$ son distintas y ninguna puede pertenecer a $T$ después de descontar la última fila perdida.
Las dos cotas de (3) resultan válidas en la **última** pérdida de cada parcial.

**Anidamiento.**
Dos parciales del mismo lado tienen conjuntos perdidos comparables.
Una fila perdida de la familia menor que sufrió $x$ eliminaciones obliga a la otra familia a perder al menos $q-x$ filas distintas.
Entre esas filas solo se pueden haber eliminado $r-x$ puntos porque las intersecciones con la fila cubierta sobrevivieron.
Se obtiene $d\ge q(q-x)-(r-x)\ge q(q-r)$.
Para $g\ge2$ la diferencia entre $q(g+1)$ y $2q-1+2g$ es $(q-2)(g-1)-1\ge0$.
Para $g=1$ solo puede subsistir $r=q-2$, con dos filas completas que cubren los dos puntos conservados de la única fila perdida por el otro parcial.
Una tercera familia anidada obligaría a la intermedia a perder simultáneamente una fila y dos.

En este último caso las desigualdades estrictas de (4) dan $h=q$ y $t_*=m-q$.
El miembro aislado del primer corte no puede ser entero porque los otros $q$ serían parciales de un mismo lado.
Si es parcial solo pierde una fila.
Como su intervalo quedó separado de los otros desde el primer paso, sería el más alejado de $I$ entre todos los parciales de su lado.
Otro parcial en ese lado le exigiría dos filas.
Así es el único y quedan al menos $q-1$ parciales del otro lado.
Solo caben dos, queda un entero y es la dirección de $F$.
Los dos parciales elegidos con una sola fila perdida podrían excluir a lo sumo dos afines de $F$.
Sin embargo todo afín de $F$ inicia o termina en el paso, y por ello es excluido por alguno de los dos.
Esto contradice $|F|=q$.

**Sin anidamiento.**
El lado sin enteros del primer corte consta de un solo punto $p$.
Al comparar su última pérdida con el primer corte afín, la holgura restante es una unidad.
Si el aumento no alcanza $g$, ambas cotas del §5 deben ser exactas.
Aparecen dos parciales a lados opuestos y $F$ completa con dirección entera.
Si el segundo parcial pierde dos filas o más, en su última pérdida $|T'\setminus T_*|\le q-1$.
En efecto, las dos intersecciones con $F$ se perdieron y los únicos candidatos del infinito fuera de $T_*$ son los dos parciales y la dirección de $F$.
Un parcial pertenece al grupo del paso y $p$ está separado de él.
Con $t_*-t'\ge q-1-r\ge g$ sale (2).
En el caso de una sola fila por parcial vuelve la contradicción $q\le2$.
Con (2), el uso estricto de (A) es válido incluso si $T\subseteq T_*$, porque $g\ge1$.

**Alcance.**
El ejemplo de prefijo alcanza igualdad de masas al dar el peso superior a $F\setminus B$.
No asegura una ejecución completa en la frontera de (A).
En el §6 los desplazamientos no negativos para pasar de columna a columna no aumentan la masa de ningún prefijo ni sufijo de grupos.
La pérdida de cada prefijo es así a lo sumo la del total, que coincide con el aumento de la abscisa final.
Esto verifica todos los contactos horizontales.
La representación única de la masa total usa la cifra binaria de $2^{12}-1$ y las cotas estrictas para once y trece sumandos.
La obstrucción de letras enteras en esquinas máximas es compatible con ese recubrimiento de etiquetas monótonas.

## 2. Control independiente

[Programa](revision_intervalos_del_plano/control.py) y [registro](revision_intervalos_del_plano/control.log).
El control utiliza la palabra de tramos alternantes con máscaras de índices.
Recupera los bloques de cada recta por las intersecciones maximales no vacías de esa recta con los conjuntos activos.
Todo bloque se recupera porque los intervalos de sus puntos se cortan por parejas, tienen una intersección común y se puede mover el corte dentro de un tramo hasta un cambio de verticales a horizontales sin perder ninguno de sus miembros.
Se enumeran todas las biparticiones de cada bloque compatibles con los dos tramos.

Para $\mathrm{PG}(2,3)$ probé también el criterio elemental de que $t$ no puede aumentar.
Después de fijar la primera recta, el plano completo y las dos clases de una baja dan 4.180 estados y 4.054 intentos de primera separación afín.
Ninguno pasa.

El control más fuerte comprueba directamente (2), permitiendo aumentos anteriores de $t$.
Se recuerdan todos los $T$ minimales por inclusión en el prefijo.
Si uno es testigo de (2), también lo es cualquier subconjunto suyo disponible.
Un estado ya es favorable a (2) si algún $T$ satisface ambas desigualdades al sustituir $t_*$ por su cota inferior $m-q$ y $|T\setminus T_*|$ por su cota superior $q+|T\setminus A|$.
Se omite su exploración.
En los demás estados se compara con cada primera separación afín.
Se usaron los planos sobre los cuerpos de tres y cuatro elementos, con todas las distribuciones posibles de a lo sumo $q-2$ bajas entre puntos del infinito y afines.
Fijar la primera recta no restringe el control por transitividad proyectiva.
Las distribuciones bastan en esos órdenes porque el grupo afín actúa transitivamente en parejas distintas de afines, en parejas distintas de direcciones y en elecciones de un afín y una dirección.
Hubo 175.540 estados y 60.646 primeros cortes candidatos tras la poda.
Todos cumplieron (2).

El control del §6 verifica geometría, balance de lados, columnas y contactos horizontales con los 24 órdenes de las cuatro direcciones.
En segunda vuelta comprobé además el programa y el registro del autor.
Su descripción por cambios de dirección conserva las mismas intersecciones.
Su recursión guarda conjuntos terminales posibles, en vez de memorizar separadores anteriores.
Reproduje ambos registros sin diferencias.
