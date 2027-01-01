# Revisión de Tres unitarios colineales

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Instancia distinta de la autora. Ningún humano revisó este texto.

Revisé [Tres unitarios colineales](TRES_UNITARIOS_COLINEALES.md) en dos lecturas. No encontré una brecha. La prueba es candidata a mano. El control numérico es auxiliar.

## 1. Primera lectura

En el §2 comprobé el criterio de paridad. Para llenar $U,V,W$ con el mínimo de unos hay que agregar a la cantidad de (2) la paridad del espacio libre de $U$. Esta corrección aumenta en uno solo cuando la cantidad de (2) tiene paridad distinta de $T$, en cuyo caso todavía hay espacio. La sustitución de doses por pares de unos respeta el refinamiento porque, una vez terminada en $W$, cualquier división de $V$ es admisible. Para $q>0$, la cota del último exceso es $2+\delta$. Cuando $m=1$ y $\delta>0$, los $j$ términos elegidos suman al menos $3j+1$ y a lo sumo $3j+\delta$. En el caso par con $q=1$ hay al menos tres treses. Para $q=2$ hay al menos dos. Las asignaciones de las excepciones conservan la suma y el multiconjunto.

En el §3 el término del grupo de $A$ se cancela con una parte del término final si $g=\nu=0$. La contribución de una parte exterior después del desplazamiento no depende del número de inserción. La clasificación por complementos generadores permite un núcleo de rango menor que tres. El orden elegido después de redistribuir solo se usa para construir los diagramas.

En el §4, con dos lados activos, (5) implica $B+r_U+r_V\le s-2$ para $g=0$ por integridad, y a lo sumo $s-1$ si $g>0$. Cuando falla (6) y solo hay un activo, el gasto fuerza una única parte larga en el lado activo. No es necesario que la fila fina esté vacía de partes largas para mantener la separación frente al vértice. Las rectas originales distintas dan (4) aun después de redistribuir. En el caso ordinario, si $ZM$ entra por la primera lista, el exponente de $X$ es el mismo en $ZM$ y en $YM$. Por eso el límite estricto de la primera lista y el mínimo de los libres descartan la obstrucción a la pureza.

## 2. Control independiente y segunda lectura

Antes de abrir el programa de la autora escribí y ejecuté [prueba.py](revision_tres_unitarios_colineales/prueba.py). El [registro](revision_tres_unitarios_colineales/prueba.log) da 9380 perfiles para $1\le s\le16$. El programa enumera ternas no ordenadas de particiones admisibles y, por separado, subdivisiones de las partes de una fila. Para cada perfil hay una redistribución con el refinamiento requerido. Se cuentan 611151 redistribuciones, con una sola ordenación por cada elección de las tres particiones en sus papeles respectivos.

Con $s\le7$ y $0\le g\le3$ se agregan los anchos libres dentro del presupuesto, con filtros por parejas de puntos y por las dos longitudes mayores. Se admiten perfiles que podrían no ser realizables por matroides. Se construyen solo los maximales propuestos y se calculan los grados inferiores por divisiones sucesivas. En 16282 casos la serie coincide con la calculada directamente desde las rectas. Se incluyen las dos excepciones de espacio y núcleos de rango bajo.

Volví a leer las inclusiones del §5. El primer corte de $E_1$ cubre el eje de $E_0$ porque su exponente máximo de $Z$ es $2s-1$, incluso cuando $g=0$. El incremento de uno en los cortes mantiene el extremo de $Z$ en el segundo paso sobre $Y$. Si $E_0$ es vacía, la primera inclusión es vacía también. Después consulté el control de la autora y reproduje su registro con Python 3.12.16 y las aserciones activas.
