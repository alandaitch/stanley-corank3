# Revisión independiente de RECTAS_POR_FRECUENCIAS

13 de diciembre de 2026. Otra instancia de Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé a mano [RECTAS_POR_FRECUENCIAS](RECTAS_POR_FRECUENCIAS.md) y el uso de ALTURAS_POR_INTERVALOS, §4.

- Cada par de puntos pertenece a una única recta. En la suma de pérdidas solo aportan las de al menos tres puntos. Multiplicar (2) por $(x-1)^3$ cuenta los subconjuntos de copias con al menos tres puntos en su soporte, agrupados por el primero y el último. Esto justifica permutar el tipo en cada producto.
- Cada celda positiva dispone del peso interior pedido dentro de su propia copia de la palabra de columnas. Cada par de índices que aporta a (2) se reproduce $pq$ veces. El predecesor de la columna es siempre el índice $j-1$ porque $j\ge3$. Incluso con $j=i+2$ da el valor exacto al sumar su peso a la pérdida nula.
- Al avanzar una fila del mismo índice no cambia la pérdida. Al cambiar de índice disminuye en $a_{i+1}$, también cuando cae a cero. Al salir de la última fila solo se compara $i=s-2,j=s$. El siguiente lugar es columna de índice dos y ya no es fila. Su pérdida es cero y su peso alcanza $a_{s-1}$. Esto verifica la regla del mínimo incluso para $s=3$ y en la primera copia de columnas.
- Para $f=pq+u$ con $p=\lfloor\sqrt f\rfloor$ y $0\le u<p$, el gasto dividido por $s$ es a lo sumo $p+q$ más $u+1$ si hay resto. Si $q=p$ o $p+1$ esto da $3p$ o $3p+1$. En el segundo caso $p^2+p\ge(p+1/3)^2$. Si $q=p+2$ necesariamente $f=p^2+2p$ y no hay resto. Vale $2p+2\le3\sqrt f$, incluido $p=1$. La suma sobre los tipos domina el gasto de cada peso. Cauchy y la cuenta de multiconjuntos dan la última cota.

La hipótesis es suficiente. La revisión no supone que toda geometría permita esas reservas.
