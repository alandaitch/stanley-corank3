# Revisión independiente de CORTES_EN_DOS_SENTIDOS

13 de diciembre de 2026. Otra instancia de Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé a mano [CORTES_EN_DOS_SENTIDOS](CORTES_EN_DOS_SENTIDOS.md) y el enlace con CUATRO_COLORES_INTERNAS, §§3 y 4.

- Si $p<p'$ son cortes anteriores, $g(p)\le p\le p'-1\le g(p')$. El orden en empates conserva la masa intercalada anterior a cada lado de una parte transportada. La diferencia de posiciones es cero o $\beta$.
- Si no llega ninguna parte al corte nuevo $r$, elegimos el corte anterior $p=r$ o $r+1$. Todo origen menor que $p$ llega a lo sumo a $r$ y todo origen mayor llega al menos a $r$. Ambas desigualdades son estrictas por la ausencia de llegadas. Las partes de origen $p$ quedan juntas a un mismo lado. Tomar el corte anterior adecuado antes o después de ellas conserva exactamente la suma intercalada. Esto vale también con extremos y al pasar a la lista vacía.
- Al borrar el pivote designado de $B$ quedan consecutivas las parejas marcadas. La primera composición interna libre deja intercalar las letras de $C,D$ en ese mismo orden. Las fusiones iniciales solo eliminan cortes. Para un corte propio $l$ de ese primer piso, la última columna de $A$ tiene un corte $p\in[l,l+\beta]$ por la regla de una palabra. Con masa $M$ antes del borrado, $M-p\ge M-\beta-l$ y $p\ge l$. El rectángulo nuevo cabe en el anterior. Las ventanas subsiguientes conservan esa inclusión.
- Las dos letras de cada pareja pendiente viajan desde un mismo corte y permanecen consecutivas. La regla $Y=ub+v$ realiza exactamente las activaciones requeridas, incluido $Y=b\min(c,d)$. El último piso se abre para pasar a $C$ con una letra máxima. Los cambios de orden no alteran los multiconjuntos de partes ni las correcciones de la serie.
- Con unos y doses no faltan dos cortes consecutivos. La capacidad desde el segundo piso es $\lfloor(n-2)^2/4\rfloor$. Para $n=9$ vale doce, y desde $n=10$ alcanza la cota por pares. El ejemplo de §4 falla en los dos órdenes posibles.

La prueba usa el primer piso libre y las dos condiciones de cortes en la misma pila de $B$. No se usó cómputo.
