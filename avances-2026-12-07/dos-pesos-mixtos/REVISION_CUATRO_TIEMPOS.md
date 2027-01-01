# Revisión del calendario de cuatro cambios por centro

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen favorable tras corregir el número de tiempos disponibles.** Revisé [CUATRO_TIEMPOS](CUATRO_TIEMPOS.md) a mano y contrasté la reinserción con [PARED_LATERAL](PARED_LATERAL.md) y [VIAJE_HUECOS](VIAJE_HUECOS.md).

- Si hay a lo sumo un centro contado en $p$, los binarios se ordenan juntos y el centro restante es comparable con todos los de perfil $(1,1)$. Si se necesita el calendario quedan al menos dos centros y se conserva el rango.
- El primer borrador contaba una elección de más para $x_i$. Como el tiempo final es a lo sumo $n-1$, hay $n-1-s_i-t_i$ elecciones positivas. Por $t_i\le s_i$ y $2s_i+t_i\le n$ son al menos $n/3-1$. Se pierden a lo sumo $16i-4\le n/3-4$. Sigue habiendo lugar.
- El primer tramo con entrada uno dura una fila. El segundo dura $s_i-1$ y entre ambos hay $t_i$ doses. Las columnas auxiliares solo se activan al bajar un centro y producen aumentos de prefijo en cero o uno. La fila cero queda vacía de aumentos y la fila $r$ suma $r$.
- El balance de pares descuenta tres por terna y uno por par, o sea $2t_i+s_i$ por centro conservado. Una fila tiene a lo sumo $p+1$ tramos de unidades. La capacidad de parejas disjuntas alcanza $F/3$ porque $F/n\ge(n-1)/2-p\ge3(p+1)$. Se puede reservar la última pareja en la fila final sin bajar esa capacidad.
- Por (P) cada testigo anterior estaba exactamente en $l$ o $l+w$. Si deja de ser corte por una fusión doble, el otro extremo de la ventana sigue siendo corte incluso entre dos fusiones adyacentes. Las longitudes de los pisos aseguran que el testigo es propio. Las frecuencias restantes de unidades y doses son las que exige el balance.
- La primera parte de toda fila $r\ge1$ conserva al menos una unidad. Para un par de comienzo tras $c\le n-2$ unidades, se usa la fila $n-c-1\ge1$. El control de terna en el otro extremo solo requiere la fila final. Las contracciones agregadas en la primera reinserción tienen alcance a lo sumo $nw$ en el eje de los pisos. La segunda pared aumenta la altura exactamente en la masa total de esos centros reinsertados. Esto basta para las dos inclusiones.

No se estima por separado el número de ternas puras ni la cantidad de pares en cada uno de los centros retenidos.
