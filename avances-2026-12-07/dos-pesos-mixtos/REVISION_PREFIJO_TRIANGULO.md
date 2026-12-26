# Revisión independiente de PREFIJO_TRIANGULO

13 de diciembre de 2026. Otra instancia de Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable** a la versión corregida de [PREFIJO_TRIANGULO](PREFIJO_TRIANGULO.md). Revisé las cuentas y las ventanas a mano. El lema da un prefijo tras pasar a una subsucesión bajo (1). El pago del tablero posterior requiere otro argumento.

## 1. Existencia de tamaños

Las rectas por centros cubren a lo sumo $O(Kn)$ pares de ordinarios, pues cada centro los reparte en grupos de tamaño a lo sumo $K$. Para $j=o(n/x)$ las restantes de hasta $j$ puntos cubren $o(n^2)$ pares. En las de más de $(1+\epsilon)\sqrt n$ puntos la cota de intersecciones da
$$
 (1-(1+\epsilon)^{-2}) I^2\le nI .
$$
Por tanto esas rectas cubren a lo sumo $O_\epsilon(nK)=o(n^2)$ pares. Esto implica (3), también uniformemente hasta cualquier $j=o(n/x)$ por monotonía.

Si $H=o(\sqrt n)$ y $H\to\infty$ se puede tomar $a$ entre $\sqrt H$ y $\min(H,n/x)$ con ambos cocientes separados asintóticamente. En efecto, $e=O(nH)$ da $n/x=\Omega(\sqrt{n/H})$. Si $e=\Theta(nH)$ y $K=\Theta(x)$, los pares hacia una recta de tamaño máximo dan $\Omega(K^2)=\Omega(e)$ restantes que superan cualquier tamaño fijo. Se conserva una misma constante al fijar después $J$.

En el último régimen $\sqrt{n/H}=o(\min(H,n/K))$ por $H=\Omega(\sqrt n)$ y $K^2=o(nH)$. Para $e=o(nH)$ también es $o(n/x)$. De (7) sale $n\sqrt{\gamma_b}=o(nH)$. La cola sobre las longitudes entre $J$ y $b$ cuesta $O(CnH/J)$. Hay dos rectas distintas por centros con al menos $H$ ordinarios porque los tres centros son independientes. Al repetir el cálculo en ellas se cuentan a lo sumo $H^2$ rectas comunes salvo incidencias en su posible intersección, que cuestan $O(n)$ pares. El error de doble cuenta es $o(nH)$. El margen final de (6) antes de truncar es al menos $1.775nH-e$, positivo de orden $nH$ cuando $e\le 5nH/4$.

## 2. Franjas

En §3 cada cadena viva al comienzo de una franja retenida vivió en los $V$ pisos previos. Esos bloques previos son disjuntos. La suma de las vidas no supera $n$, luego la suma de las cantidades iniciales de cadenas es a lo sumo $n/V$. Los tramos entre cadenas pueden conservar sus separadores cuando estas mueren. La pérdida por exigir persistencia es $O(nV+HV)$ y el desperdicio por anchos es $O(n\max(a,J))$ usando el ancho que corresponda. Ambos son $o(nH)$.

En (5) se tiene $a^2=o(n)$ y $a^2=o(Hn/K)$ porque $a=o(H)$ y $a=o(n/K)$, con $H\le K$. Así $\gamma_a\gg H,K$. La división por $V$ conserva la capacidad necesaria y $nH/(aV)=o(\gamma_a)$ controla los descensos adicionales en cada tamaño. En (6) la holgura de al menos $e/4$ respecto de la cobertura pedida absorbe los redondeos y las pérdidas. El último piso libre de cada franja impide una escalera vacía anterior.

## 3. Espacios libres y contabilidad de (9)

Para los grupos anteriores al penúltimo el sufijo libre crece hasta que se libera el grupo completo. En los dos últimos grupos, con origen al comienzo del par, el intervalo libre es
$$
 [\max(g-s,1),\ g+h-s-\max(h-s,1)).
$$
La versión inicial lo dejaba fijo después de crecer. Con $g=8,h=3$ pasa de $[6,8)$ a $[5,7)$ entre los pisos dos y tres. La corrección contempla el traslado hacia la izquierda si $g>h$. Al trasladar la partición con el tramo, cada corte trasladado en uno tiene testigo en la posición previa. La longitud y el número de fragmentos no cambian. Cuando crece, el extremo derecho es fijo y se puede restringir la misma partición al intervalo anterior. Esto incluye el intervalo vacío para $\min(g,h)=1$.

En las posiciones fijas la fusión no reabre cortes interiores antiguos, pues se mantienen las posiciones libres. Si se pierde el testigo $l+1$ al fusionar antes, el entero $l$ coincide con el extremo izquierdo del tramo o queda dentro de él. En el primer caso sigue el testigo $l$. En el segundo no hay corte nuevo en $l$.

Verifiqué los cuatro tipos de apariciones en (9).

- Cada intervalo que queda lleno y fijo se cobra a lo sumo $H$ veces. Hay $O(n/a^2)$ por ancho.
- Mientras avanza un sufijo libre, cada fragmento en crecimiento toma cada valor a lo sumo una vez. Para el valor $j$ hace falta $g\ge j+2$ antes de la terminación. Cada frontera adicional agrega a lo sumo un fragmento. Así se obtiene $n/(j+2)+O(n/a)$ para $j\ge2$ y $R_2+O(n/a)$ para $j=1$.
- Los tramos parciales que incluyen grupos terminados se cuentan entre el primero y el último de los días de terminación en cada intervalo. El orden de tamaños con una excepción da a lo sumo dos tramos por piso. Cada variación entre días consecutivos se utiliza a lo sumo en un intervalo. Su suma es $O(H)$.
- Un fragmento derecho lleno e inmóvil que no se haya contado con un intervalo completo o con grupos terminados exige una frontera en la posición $r_i-j$. Puede cobrarse allí hasta $g_i$ veces.

Para un bloque completo y un tamaño fijo, el total de pesos posibles en el cuarto tipo es $O(a^2+H)$ porque los extremos de grupo están en una zona de largo $B_0$. Solo el primero puede prolongarse hacia atrás. La probabilidad de frontera interior es $O(1/a)$. No se necesita independencia dentro del bloque. Con independencia entre bloques resulta una suma de varianzas sobre los tamaños de orden $O((a^2+H)n)=o(n^2)$. Algún giro conjunto tiene suma de cuadrados de las desviaciones a lo sumo esa cantidad. Las fronteras fijas entre bloques cuestan $O((n/a^2+1)H)$ por tamaño y las del fragmento incompleto $O(a^2+H)$. Estas cotas dan (9).

## 4. Alineación y disolución

Tras ajustar la paridad con $b$, el resto módulo $D$ se corrige con un único $2l$ en $[0,D)$. En los $b$ pasos cada testigo se mueve a lo sumo uno por vez. La separación entre testigos es al menos $D-a>0$. El último ancho termina en $D-1+l$ y no aumenta durante los pasos. Mover primero los cortes impares y luego los pares lleva los interiores por dos secuencias estrictas de anchos. Cada valor aparece a lo sumo dos veces por tramo. Los extremos cuestan $O(D)$ apariciones y los primeros pasos $O(nb/D)=o(n)$ en total.

En cada tramo interior de tamaño $D$, el primer corte de una división tiene como testigo el extremo derecho anterior. Después se desplaza uno por vez. En la modificación final de $(3,1)$ a $(2,1,1)$ los cortes 2 y 3 tienen testigo en 3. El gasto de las divisiones en unidades es a lo sumo $n/2+n/4+O(1)$. En parejas es a lo sumo $n/4+3n/8+O(1)$. Para tamaños superiores alcanza $n/2$. Los dos extremos externos cuestan $O(D^2)=o(n)$.

Al sumar (9), las fracciones máximas sobre $n$ son $7/8$ para tamaño dos y $7/10$ para los mayores. Los errores adicionales son $o(\gamma_j)$ y se tiene $\gamma_j\ge(1-o(1))n$ en todo el intervalo usado. Las unidades quedan bajo $R_2+3n/4+o(e)$, con $n\le(1+o(1))e$. Hay por tanto un mismo margen positivo en (2). Las dimensiones de los pisos adicionales suman $O(D)=o(n/K)$ en la dirección del apilado y el último piso con partes de a lo sumo dos recibe cualquier continuación.
