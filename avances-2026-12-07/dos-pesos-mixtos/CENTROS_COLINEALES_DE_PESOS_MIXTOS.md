# Centros colineales de pesos mixtos y peso exterior al menos dos

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Resultado

**Teorema candidato a mano.** Sea $N$ de rango tres sin lazos. Fijemos un entero $b\ge2$. Supongamos que hay al menos tres puntos de la simplificación cuyo peso difiere de $b$ y que todos esos puntos son colineales. Sus pesos pueden ser distintos. Sean $r$ el rango del dual y $h$ el vector de su complejo de independencia. Con $h_{-1}=0$, si
$$
                          h_{r-2}\ge h_{r-3},
$$
entonces $h$ es una O-sucesión pura.

Así, bajo esta condición sobre $h$, basta una recta fuera de la cual todos los pesos sean iguales y al menos dos. Si hay menos de tres puntos de peso diferente al común, se puede completar esta consecuencia con [Tres colas](TRES_COLAS.md), asistido por cómputo. En el caso de la simplificación de tres puntos el certificado es la caja de lados dados por los tres pesos.

Escribimos $A$ para la recta de los puntos de peso distinto de $b$, que llamamos centros. Los demás puntos son ordinarios. Usamos [Dos cadenas](CADENAS_DE_CENTROS_COLINEALES.md), abreviado DC, con $d$ ordinarios, $g$ de ellos en $A$ y $s=d-g\ge1$ exteriores. Si los pesos de todos los centros son iguales ya se aplica el corolario de DC.

## 2. Dos cadenas con distintos pesos

Conservamos $H,\delta,C,R$ de DC para el conjunto de todas las particiones de los exteriores en rayos de los centros. Si
$$
                          H+\delta+C+2R<2s,                            \tag{1}
$$
basta redistribuir las partes **entre centros de igual peso** de modo que el resultado admita dos cadenas no vacías de refinamientos. No se requiere igualdad de pesos ni dentro de una cadena ni entre las dos.

En efecto, se puede aplicar DC, §3, sin el traslado de una parte larga entre filas. En el caso que lo requería se tenía igualdad en el presupuesto, pues $g=B=e=0$ y $f_U+f_V=T_U+T_V$. La construcción del núcleo y su dilatación no dependen de los pesos de los centros.

Sean $a_i$ los pesos de los centros en el orden de inserción, $D=\sum_i a_i$ y $v_i=\sum_{j<i}a_j$. El paso $i$ suma $a_i$ pisos al eje de su cadena. La composición de su escalera $E_i$ consta del grupo inicial $bg+v_i$ si es positivo, seguido por los tamaños $bk$ para las partes $k$ de su partición $P_i$. La masa antes del paso es $bd+v_i$. La primera inclusión en cada cara de DC, §4, usa el desplazamiento $v_i$ en lugar del producto del número previo de centros por el peso común. Al iniciar la segunda cadena las capas de la primera tienen $X<v_i$ y $Z<bs$, de modo que el corte $bg+v_i$ basta. En cada transición interna, el corte y el total aumentan en el peso del centro anterior.

Con $[a]_t=1+t+\dots+t^{a-1}$ e $I$ el núcleo dilatado, las identidades de DC, §4, toman la forma
$$
 \begin{aligned}
 H_N(t)&=t^D H_I(t)+\sum_i [a_i]_t\,t^{D-v_i-a_i}H_{E_i}(t),\\
 (1-t)^2H_{E_i}(t)&=1-t^{bs}+\sum_{k\in P_i}
                         (t^{bd+v_i}-t^{b(d-k)+v_i}).
 \end{aligned}
$$
Aquí $H_N$ es el polinomio $h$ del dual. El coeficiente total de $1-t^{bs}$ tras multiplicar la primera identidad por $(1-t)^2$ es $[D]_t$ por telescopado. El término de la parte $k$ es
$$
                     [a_i]_t t^{D-a_i+b(d-k)}(t^{bk}-1).
$$
Solo importa el peso del centro receptor y el tamaño de la parte. Esto demuestra la afirmación, incluido el cambio de orden de los centros.

### Criterio para una cadena

Para un grupo de centros de un mismo peso sean $H_*$ la suma de sus partes largas y $C_*$ la cantidad de doses. Se puede formar una sola cadena si el grupo tiene un único centro o si
$$
                              H_*+C_*\le s .                          \tag{2}
$$
Si no hay partes largas ordenamos por cantidad decreciente de doses. En otro caso reunimos todas las partes largas en la primera partición. Ponemos en ella tantos doses como se pueda, hasta $q=\lfloor(s-H_*)/2\rfloor$. Si alcanza para todos, bastan unos en las filas siguientes. Si sobran doses, su cantidad es a lo sumo $s-H_*-q\le q+1$. La segunda partición puede tener hasta $q+\sum_{k\text{ largo}}\lfloor k/2\rfloor\ge q+1$ doses subdividiendo la primera. Cualquier cantidad menor se obtiene partiendo algunos doses en unos. Completamos con unos.

## 3. Puntos de peso al menos cuatro

Como en DC, §1, se truncan todos los pesos en cuatro solo para verificar el presupuesto de cortes. Si un punto $p$ tiene peso al menos cuatro, las rectas por él ya consumen el presupuesto completo. En efecto, en la lista truncada aportan exactamente la masa de los demás puntos. Por tanto toda recta que evita $p$ pesa a lo sumo cuatro también en los pesos originales. Una recta contiene al menos dos puntos, por lo que no puede contener un peso truncado si su masa truncada es a lo sumo cuatro.

Si $b\ge4$ tomamos $p$ exterior. No puede haber otro ordinario $q$, pues alguna recta entre $q$ y un centro evitaría $p$ y tendría masa al menos cinco. Así $s=d=1$ y todas las particiones son iguales. Se cumple (1) y sirven dos cadenas cualesquiera.

Supongamos ahora $b=2,3$ y un centro $p$ de peso al menos cuatro. Los demás centros solo pueden tener grupos exteriores de un elemento. Toda recta sin centros tiene hasta dos ordinarios. Queda $R=0$ y solo contribuye a (1) la lista de $p$. Su aporte es estrictamente menor que $2s$, ya que cada parte $k$ aporta $(2k-3)_+<2k$. Tomamos una cadena con $p$ y otra con el resto, sin redistribuir.

## 4. Los dos pesos restantes

En adelante $b=2,3$ y los centros pesan menos de cuatro y distinto de $b$. Como ya cubrimos un solo peso de centros, se presentan los dos pesos posibles. Al descontar $A$ quedan a lo sumo $bs$ para los cortes de las demás rectas, en la notación de DC.

**Caso $b=2$.** Los centros son unitarios y triples. Cada triple aporta $2k-1\ge k$ por parte $k$ y por tanto al menos $s$ en total. Además $2k-1>(2k-3)_+$ para cada $k\ge1$. Los unitarios aportan $(2k-3)_+$ y las rectas sin centros aportan exactamente $2R$ en total. Esto prueba (1).

Hay uno o dos triples. Si hay dos, todas las partes de ambos tienen tamaño uno y también las de los unitarios. Si hay uno, forma una cadena de un término. Para los unitarios queda coste a lo sumo $s$, que domina $H_*+C_*$ pues $2k-3\ge k$ para $k\ge3$. Así se aplica (2).

**Caso $b=3$.** Los centros son unitarios y dobles. Las partes de los unitarios cuestan $3k-3$ y las de los dobles cuestan $3k-2$. Multiplicando por $2/3$ las primeras dominan $(2k-3)_+$ y las segundas lo superan estrictamente. Las rectas sin centros de longitud $k\ge2$ aportan tras este ajuste $2k-8/3\ge2(k-2)$. Queda probado (1).

Cada centro doble consume $s$ más la suma de $2(k-1)$ sobre sus partes. Hay a lo sumo tres centros dobles. Para los unitarios quedan a lo sumo $2s$ y cada parte larga cuesta al menos $2k$. Cada dos cuesta tres. Así $2(H_*+C_*)\le2s$. Si el centro doble es único ya forma una cadena. Con dos o más, después de descontar $s$ por cada uno queda a lo sumo $s$. Para cada parte larga $2(k-1)\ge k$ y para cada dos quedan dos unidades de coste. Los dobles también satisfacen (2).

En ambos casos se obtienen dos cadenas, una por peso de centro. El §2 da la conclusión. $\square$

## 5. Controles

El [programa](control_centros_colineales_de_pesos_mixtos.py) usa los de [DC](control_cadenas_de_centros_colineales.py) y [Tres unitarios](control_tres_unitarios_colineales.py). El [registro](centros_colineales_de_pesos_mixtos.log) se reproduce con `python3 -B control_centros_colineales_de_pesos_mixtos.py` y los tres archivos en la misma carpeta.

Se verificaron $4952$ perfiles con pesos menores que cuatro y $1155$ con algún peso mayor o igual a cuatro. Se compararon los coeficientes del numerador de incidencias tras dividir por $(1-t)^3$ con el conteo por columnas del ideal de divisores. Se permiten perfiles artificiales. Los controles no intervienen en la prueba.
