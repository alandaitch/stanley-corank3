# Ampliaciones con certificado de cualquier geometría ponderada de rango tres

Sea $S$ un espacio lineal de rango tres con pesos enteros positivos.
Elijamos una recta $A$ y al menos dos puntos distinguidos en ella.
Las demás clases de $A$ tienen peso uno.
En particular, podemos distinguir todas las clases originales sobre $A$.
Fuera de $A$ los pesos $w_q$ pueden ser arbitrarios. Su suma es $k$.

**Teorema.** Supongamos que entre los exteriores aparece cada peso desde uno hasta su máximo.
Agreguemos $g$ puntos unitarios genéricos sobre $A$.
Genérico significa que, fuera de $A$, sólo forma parejas ordinarias con los puntos existentes.
Para todo $g$ suficientemente grande hay un certificado puro del dual.
El umbral es efectivo e independiente de los pesos de los distinguidos.
Después pueden dilatarse simultáneamente todos los pesos no distinguidos.

**Corolario.** Cualquier geometría ponderada de rango tres es restricción de una geometría ponderada certificada.
Se conservan exactamente sus incidencias y las multiplicidades de todas las clases existentes.

## Un tablero firmado

Consideremos los pisos y las partes distinguidas del [tablero sobre una recta](PARTES_DISTINGUIDAS_EN_RECTA.md).
Sea $c$ la cantidad inicial de unitarios sobre $A$ fuera de los distinguidos.
Ahora el grupo $j$ de cada lápiz por $p$ tiene masa $g_{pj}=\sum_{q\text{ del grupo}}w_q$.
Cada lápiz tiene masa total $k$.
Las alturas se calculan con las mismas fórmulas $z^p_u=\sum_j(g_{pj}-u)^+$, $d^p_s=\#\{u:z^p_u≥s\}$.
Son independientes del número de puntos genéricos agregados.

Para $g=0$ definamos las demandas firmadas
$$
 D_i=\sum_{L\text{ sin distinguidos}}(w(L)-i-1)^+
     -\sum_{q\notin A}(d_q-1)(w_q-i-1)^+,\qquad i≥1.
$$
Aquí $d_q$ es el grado en la semilla.
El primer término jamás incluye $A$.
Las demandas podrían ser negativas o aumentar entre niveles.

Después de las $g$ incorporaciones las demandas valen
$$E_i(g)=D_i+g v_i,\qquad v_i=\#\{q\notin A:w_q≥i+1\}.$$
Cada nuevo punto agrega una recta de peso $w_q+1$ por cada exterior.
A la vez, el grado de cada exterior aumenta en uno.
Su contribución neta por incorporación es
$(w_q-i)^+-(w_q-i-1)^+=\mathbf1_{w_q≥i+1}$.
Los puntos agregados tienen peso uno y no generan correcciones en estas demandas.

Si conseguimos cadenas de sumas $E_i(g)$, el mismo tablero construye un ideal puro.
En efecto, la cantidad de partes de cadena de tamaño $m≥2$ es $E_{m-1}(g)-E_m(g)$.
Esto resta $d'_q-1$ copias por cada corrección puntual con $w_q≥m+1$, usando el grado actual.
Las partes distinguidas cuentan por separado las rectas por su punto y la corrección de éste.
Por diferencias consecutivas se obtiene exactamente el numerador matroidal hasta grado $n-3$.
La construcción mediante el pivote y su dilatación conservan las mismas propiedades.
La capacidad en el piso $s$ vale $c+g+k-s-\sum_p d_s^p$.

## Certificación para todos los tamaños suficientemente grandes

Escribamos $a=\max_q w_q$.
Para $i<a$, $v_i>0$ y $v_i-v_{i+1}>0$.
La segunda desigualdad usa que aparece el peso $i+1$.
Para $i≥a$ las correcciones puntuales desaparecen.
Entonces $D_i$ es una suma ordinaria de bisagras positivas de rectas.
Decrece estrictamente entre niveles consecutivos mientras el inferior siga positivo.
Todas las demandas son cero para $i≥k$ porque las rectas consideradas pesan hasta $k+1$.
Por tanto, a partir de un $g$ efectivo, las necesidades positivas forman un prefijo estrictamente decreciente.
Para obtenerlo, imponemos $D_i+gv_i≥1$ y $D_i-D_{i+1}+g(v_i-v_{i+1})≥1$ cuando $i<a$.

Para cada entero $h≥0$ usemos la cadena formada por los valores positivos
$$\min(k,(E_i(g)-hk)^+).$$
Las etiquetas decrecen estrictamente salvo repeticiones en $k$. Suman $E_i(g)$ en cada nivel.
Escribamos $J≤k-1$ para el último índice potencialmente no nulo.
En cada piso consumen a lo sumo
$$
 \left\lceil\frac{E_1(g)}k\right\rceil+
 \sum_{i=1}^J\left\lceil\frac{E_i(g)}k\right\rceil
 ≤\frac{D_1+\sum_iD_i+(J+1)(k-1)+g(v_1+\sum_i v_i)}k.
$$
La primera etiqueta consume dos plazas. Los redondeos usan integridad de las demandas.
Si $J=0$, podemos omitir todas las cadenas.

Sea $u$ la cantidad de exteriores unitarios.
Cada exterior de peso $w≥2$ aporta exactamente $w$ a $v_1+\sum_i v_i$.
Así la pendiente del último miembro es $(k-u)/k<1$.
La capacidad de cada piso crece con pendiente uno.
Definamos $L=\max_{1≤s≤k}(\sum_p d_s^p-k+s)$.
Alcanza imponer adicionalmente
$$gu≥D_1+\sum_iD_i+(J+1)(k-1)+k(L-c).$$
Desde ese entero en adelante todos los pisos admiten las cadenas.
Las cotas no involucran los pesos de los distinguidos.
Esto prueba el teorema.

Para el corolario, distingamos todas las clases existentes de $A$.
Si falta algún peso entero hasta el máximo exterior, incorporemos una clase exterior de ese peso.
Cada nueva clase exterior se coloca libremente, completando las incidencias sólo con parejas ordinarias.
Ninguna recta previa cambia. La simplificación sigue teniendo rango tres.
Estos puntos hacen aplicable el teorema.
Después agregamos los genéricos unitarios sobre $A$ según la cota probada.
Restringir a los puntos originales recupera la geometría y sus masas. □

**Alcance.** El certificado corresponde a la ampliación.
Recuperar un certificado de la restricción original sigue siendo un problema abierto.

El [programa](semilla_exterior_firmada.py) reconstruyó 170 ampliaciones y 2.469 pisos.
En 41 semillas encontró necesidades negativas antes de ampliar.
En 95 encontró algún ascenso inicial. [Registro](semilla_exterior_firmada.log)

El [constructor independiente](../geometry/rev_extension_firmada.py) verificó 100 espacios y 2.303 pisos.
En 89 casos agregó pesos exteriores faltantes antes de ampliar la recta.
Reconstruyó las ventanas y el numerador. [Registro](../geometry/rev_extension_firmada.log)
