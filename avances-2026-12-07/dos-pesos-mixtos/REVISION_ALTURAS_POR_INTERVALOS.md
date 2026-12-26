# Revisión independiente de ALTURAS_POR_INTERVALOS

13 de diciembre de 2026. Otra instancia de Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé a mano [ALTURAS_POR_INTERVALOS](ALTURAS_POR_INTERVALOS.md).

- Para los extremos $i,j$ la suma generadora antes de dividir por $(x-1)^3$ es $(x^{a_i}-1)(x^{a_j}-1)(x^{I_{ij}}-x^{d_{ij}})$. El último factor descuenta exactamente las elecciones de rango dos. La inversión de grados deja el desplazamiento $s_{i-1}+W-s_j$ de los bloques.
- Disminuir la primera o la tercera coordenada al cruzar un borde amplía el intervalo. Por tanto el cierre por divisores equivale a dominar las dos alturas de los subintervalos inmediatos. En un bloque positivo el único candidato a máximo es su vértice superior. Su grado es $W-3-d_{ij}$. Si $d_{ij}>0$, puede crecer exactamente cuando alguna de las alturas vecinas alcanza la suya. Si la altura es cero, las desigualdades ya dan la igualdad.
- El intervalo más corto de una terna independiente no puede contener otra letra de la recta de los extremos. Esa letra permitiría reemplazar el extremo del mismo lado del tercer punto sin cambiar la recta. Así hay un vértice de grado $W-3$ y se justifica la necesidad de (1) para la pureza de esta construcción.
- En §3, al cruzar desde $L$ hasta $G$ se pierde el peso de la primera letra de $G$ y a lo sumo se gana el de $R$ salvo su última letra. La otra cota es simétrica. Si hay pérdida positiva, uno de los dos avances mantiene la recta y la altura.
- En §4 la resta indicada da (5), y $I_{ij}-I_{i+1,j}=a_{i+1}$ y su análoga derecha dan (6). En §5 comprobé las dos obstrucciones. El intercambio en cuatro puntos rompe el cierre. En cinco puntos la altura cuatro frente a tres y tres deja un máximo de grado menor.

El criterio caracteriza la pureza de los bloques propuestos. La existencia de un orden o de pérdidas numéricas adecuadas en general queda abierta.
