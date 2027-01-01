# Revisión independiente de SECANTE_FINAL

13 de diciembre de 2026. Otra instancia de Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé a mano [SECANTE_FINAL](SECANTE_FINAL.md), con especial atención al uso del tablero con filas repetidas y a la frontera móvil. Las condiciones sobre la pieza de las marcas y los tamaños forman parte del resultado.

## Balance de los dos extremos

Sean $S_v^{\rm ini},S_v^{\rm fin}$ los sumandos de $S_v$ antes y después del tablero. Se consumen $t-S_v^{\rm ini}$ entradas cero en el prefijo y $g-S_v^{\rm fin}$ en el final. Esto incluye el caso de otra secante final que usa el mismo ordinario que $F$. Su conjunto de marcas es disjunto del de $F$. Por tanto el saldo de la torre es $k=n-t-g$ y conserva todos sus incrementos positivos. La disponibilidad de ceros se deduce de $t+g=o(n/K)$. Se tiene $k\sim n$.

Los $g$ pisos finales gastan en incrementos exactamente $\binom g2$, todos sobre $F$. Las demás partes terminales solo usan pesos propios. La masa ordinaria de los $k$ pisos intermedios es $gk+\binom k2$. El margen libre es $e-U$ por el recuento de pares. Si $e=\Theta(n^2)$, reservar $gk$ para la cola deja margen de ese mismo orden. El cálculo de [CONTINUACION_CADENAS](CONTINUACION_CADENAS.md) usa las cotas de órdenes de magnitud y las etiquetas, que se conservan aquí. Los nuevos cortes de la cola tienen el testigo a distancia $w$, incluso el que antes era extremo de la composición sin cola.

## Rondas con pocas restantes

La cota (3) usa las incidencias de las $v$ rectas activas después de descartar sus posibles puntos de $F$. En cada ordinario fuera de $F$, una multiplicidad $j$ causa $j-1\le\binom j2$ repeticiones. Quedan a lo sumo $n-g+\binom v2$ incidencias. Al restar $(i+1)v$ de las originales y luego $k$, se obtiene (3), con $t$ y sin un coste adicional $g$.

Por (2) y la separación de las etiquetas altas en cada torre, los bloques de asignaciones sucesivas que tocan la zona superior tienen longitud acotada y no llegan a $k$. En las filas disponibles hay $g$ copias de $k$ y el resto conserva los saltos acotados hasta el último nivel. La primera ronda usa las ofertas por índice de [TORRES_DISPERSAS](TORRES_DISPERSAS.md), §3. En el prefijo regular $E_i\le K\beta_i$ implica que las diferencias de demanda superan uniformemente a los saltos. Las salidas menores que $k$ son estrictamente decrecientes porque las diferencias de $E$ conservan una fracción positiva de las de $D$. La primera etiqueta requiere dos filas incluso sin prefijo regular.

Para un nivel $i\ge2$ que aún vive y sin pérdida en la diferencia anterior, $v=\beta_i\ge f_i/K$ da $t=o(v)$ y
$$
 \nu_i-f_i\le v^2/2-iv+o(v)+O(i+1).
$$
Así $i\le v/2+O(1)$ y la cantidad de pagos posteriores menores que $k$ es a lo sumo $v/\sqrt{i+1}+O(1)$. Los empates en $k$ no consumen diferencia. Si se perdió parte de la diferencia entre $i-1$ e $i$, basta usar $\beta_{i-1}$ en la estimación de [TRIANGULO_DISPERSO](TRIANGULO_DISPERSO.md), §4. Se tiene $\beta_{i-1}/K\to\infty$ y $D_i\le K\beta_{i-1}$. Además en la construcción concreta del prefijo los tamaños usados son $o(n/x)$, de modo que también $\beta_i/K\to\infty$ allí por [MARCAS_LIVIANAS](MARCAS_LIVIANAS.md), (3).

Los $g=O(x)$ empates posibles y los $O_r(x)$ huecos conservan las cotas del coste regular. Para la dispersión se trabaja en los niveles de índice al menos $\epsilon x$, donde $\nu_i=D_i$. Sigue valiendo la estimación por pares a distancia y caída fijas, pues hay $O(e)$ filas y diferencias de restos de orden al menos $x$ en esos niveles. La contradicción de margen se aplica al primer fallo. Cuando corresponde reponer el desplazamiento, la cota de incidencias para $K=\Theta(x)$ da diferencias de orden al menos $e$ en los índices fijos. Las rebajas conservan una fracción positiva y la primera ronda no cambia.

## Las dos zonas

Una fila asignada a una torre cuenta para la zona izquierda hasta su propia longitud, incluso cuando la etiqueta era menor. Por eso cada zona tiene espacio en cada piso y, al pasar al siguiente, una sola pierde una unidad. La frontera común está entre dos posiciones a distancia cero o $w$ según qué zona pierde capacidad.

En la zona derecha de masa constante, una parte que antes ocupaba $[u,v]$ y baja en una unidad ocupa ahora $[u,v-w]$ después de soltar $[u-w,u]$. Sus cortes nuevos se apoyan en $u,v$ anteriores. Las partes que permanecen se trasladan $w$ a la izquierda. En la zona izquierda de masa constante los comienzos quedan fijos y se suelta por la derecha. En la zona que pierde capacidad el origen es fijo y funciona la regla usual de MT. La muerte de una parte de dos deja dos unidades antes del posible descuento. Esto verifica la ventana también en la transición donde cambia cuál de las zonas pierde masa.

Separar las dos corridas de la primera cadena ordinaria mantiene una cantidad acotada de corridas especiales. Se añaden a lo sumo dos unidades por corrida en un paso y se descuenta a lo sumo una en total. Las persistentes se mueven juntas. El atraso inferior cuenta incluso la doble liberación del final de cadena si su primera etiqueta es una salida. La igualdad de su suma con $C$ solo necesita una fila de cada largo positivo menor que $k$. En el largo $k$ los pedidos que quedan se asignan juntos. Al omitir los pisos extremos se puede volver a dividir en bloques desde el segundo piso, con pérdida total $O_r(x\sqrt x)=o(e)$ por los fragmentos y esos extremos. Así se aplican las reposiciones por rectángulos.

Al llegar a $k$ todas las filas de largo $k$ están en la derecha. El piso siguiente exige solo cortes ya presentes en el intervalo de marcas. En los demás pasos finales se acorta la última parte o se eliminan cortes. Verifiqué las dos posibilidades de §6 con cuatro marcas. En el caso uniforme cada caja de tres factores tiene dos cortes interiores, alguno de ellos conservado. En la terna más un exterior las proyecciones del producto tienen los límites afirmados. Esto completa la revisión.
