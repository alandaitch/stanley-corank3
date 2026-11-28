# Desviaciones alrededor de los múltiplos del ancho impar

Usamos las [franjas verticales por mitades](../geometry/FRANJAS_POR_MITADES.md).
Sea d un divisor común de los rayos, y H≤d+1 la mayor exterior.
Escribamos o para la parte impar de d.

**Teorema.** Para cada longitud exterior ℓ definamos
$$ j(\ell)=\min(s,o-1-s),\qquad s=(\ell-1)\bmod o. $$
Sea J el valor máximo. El centro admite cualquier multiplicidad positiva en cualquiera de estos casos.

- La parte impar o es hasta quince.
- J≤3.
- J≥1 y o≥2J·Tⱼ, usando Tⱼ=J(J+1)/2.

Los puntos exteriores pueden tener cualquier multiplicidad común positiva.

**Plegados.** La primera conclusión es el [resultado para anchos impares pequeños](FRANJAS_IMPARES_HASTA_QUINCE.md).
Supongamos o≥17. Cada exterior contribuye una cadena de cada longitud 1,…,ℓ−1.
Al retirar filas enteras y pares complementarios, ese prefijo se pliega hacia la mitad.
En un ancho par r queda el prefijo de largo min(s,r−1−s), con s=(ℓ−1) módulo r.
Puede quedar asimismo una cadena de longitud r/2.
En la etapa siguiente se retira inmediatamente esa cadena como fila completa.
En efecto, si el prefijo anterior tenía largo t, se eliminan los pares i,r−i disponibles.
Sobreviven sus primeros min(t,r−t−1) términos y, separadamente, el medio si estaba.
Reducir de nuevo el residuo, incluso cuando estuvo reflejado, produce la misma pareja de residuos complementarios.
Es la inducción binaria de las [capacidades por longitud](../geometry/FRANJAS_DE_ANCHOS_VARIABLES.md).

Al llegar al impar o, retiramos también i,o−i para i≤(o−1)/2.
No queda ninguna cadena central adicional.
Cada exterior deja exactamente 1,…,j(ℓ). Denotemos sus multiplicidades por c₁≥⋯≥cⱼ.
El área restante es oh, donde h designa la altura aún vacía.
Si h=0, terminamos. El último corte superior interno, si existe, es m=(o−1)/2.
Nuestra primera fila debe marcar m o m+1.
Las etapas pares anteriores siempre empalman usando el borde derecho de cada subfranja.

## Cadenas de hasta tres

Sea J≤3, poniendo c₂,c₃ en cero cuando corresponda.
Usaremos filas con algunos treses al comienzo y después doses y unidades.
Reservemos al inicio de cada fila una cantidad s de unidades, donde s vale cero o uno.
Tomemos s=1 si m≡1 módulo tres, y cero en otro caso.
Distribuyamos los treses casi igualmente, colocando más arriba las filas con más treses.

La capacidad para treses de cada fila es al menos ⌊(o−1)/3⌋.
Tenemos c₃≤oh/6 y ⌈o/6⌉≤⌊(o−1)/3⌋ pues o≥17.
Por eso caben. En las posiciones restantes de cada fila pongamos tantos doses como hagan falta.
Caben si las unidades restantes alcanzan las paridades impares de esas longitudes.
Hay hasta h longitudes impares. Como c₁≥oh/6≥2h, la reserva dejó al menos h unidades.

El prefijo de treses de la fila inferior nunca sobrepasa al superior.
Las fronteras comunes se conservan y los restantes saltos inferiores miden hasta dos.
La posición m o m+1 coincide con una frontera del prefijo por la elección de s.
Si ya quedó después del prefijo, allí los saltos son hasta dos.
Todas las distancias son horizontales y el perfil es el requerido.

## Tandas de longitud decreciente

Sea J≥1 tal que o≥2J·Tⱼ.
Las c₁ cadenas unitarias cumplen c₁≥oh/Tⱼ.
Ordenemos todas las longitudes no unitarias de mayor a menor.
Partamos esa lista en tandas sucesivas de hasta h longitudes.
A cada tanda le damos una subfranja de ancho igual a su máximo t.

En cada fila colocamos una cadena de la tanda llegando al borde derecho.
Antes de ella ponemos unidades. Completamos con filas enteramente unitarias si faltan cadenas.
Los tamaños decrecen desde arriba hacia abajo.
Así las marcas superiores también aparecen en la fila inferior.
El borde derecho completo impide atajos desde otras subfranjas.

El costo unitario de todos los rellenos es a lo sumo (h−1)J.
En efecto, completemos la lista con ceros hasta un múltiplo de h.
En cada tanda el desperdicio es a lo sumo h−1 veces máximo menos mínimo.
Las diferencias suman a lo sumo J por el orden de toda la lista.
Una fila ficticia de longitud cero se llena completamente con unidades.
Como c₁≥2Jh, sobran al menos J columnas completas unitarias.
Coloquemos algunas al inicio y las otras al final.
Entre fronteras de subfranjas hay a lo sumo J posiciones.
Así podemos colocar una de sus fronteras exactamente en m.
Si las subfranjas ocupaban menos que m, basta alinear su borde derecho.
La costura queda cubierta. Esta construcción adapta el [relleno rectangular por tandas](../local/CILINDRO_DE_UN_RAYO.md).
Las marcas ajustadas cumplen todas las distancias. □

**Otra holgura.** El [redondeo para anchos arbitrarios](FRANJAS_CON_RECTAS_ORDINARIAS.md) usa sólo c₁−c₂.
Esta diferencia cuenta exactamente las exteriores con j(ℓ)=1.
Para o≥5 equivale a ℓ≡2 o −1 módulo o.
Por tanto basta que su número alcance ⌊o(o−1)/4⌋, aun sin limitar J.

## Diseños transversales perforados

Consideremos un diseño transversal con q+1 grupos de q puntos.
Agregamos un centro por esos grupos. Podemos borrar hasta un punto por grupo.
El [pegado por los techos físicos](../geometry/TECHOS_ENTRE_RAYOS.md) permite corregir sus anchos q o q−1.

Supongamos q impar, y que se borra exactamente un punto de cada grupo.
La corrección consume 2q−3 cadenas de cada longitud menor que q.
El plegado resta demandas complementarias y así esas correcciones se cancelan.
Se pueden pagar: cada exterior inicialmente contiene q+1 puntos.
Los q+1 puntos borrados aparecen en q(q+1) incidencias.
Por eso quedan al menos q(q−1)/2 exteriores que perdieron hasta un punto.
Esta cantidad supera 2q−3 para q≥4.

Una exterior que perdió t puntos contribuye ahora una longitud q+1−t.
Entonces su prefijo plegado mide hasta max(0,t−1), adoptando cero para t=0.
Si cada exterior perdió hasta J+1 puntos y q≥2J·Tⱼ, aplicamos las tandas.
También sirven J≤3 y la prueba de anchos hasta quince para órdenes chicos.
La construcción permite colinealidad creciente del conjunto borrado.

Existen ejemplos en todos los órdenes primos q suficientemente grandes.
Enumeremos los grupos mediante GF(q) y un grupo adicional en el infinito.
Las exteriores son las funciones afines x↦ax+b, con valor a en el infinito.
Borremos el punto x↦xᵗ en cada grupo finito, y un punto en el infinito.
Un polinomio no nulo de grado t≥2 tiene hasta t raíces.
Así las exteriores pierden hasta t+1 puntos.
Tomando exponentes t crecientes permitidos por q≥2t·Tₜ se obtiene una familia infinita.

El [control](residuos_cortos.py) calculó las rectas y techos de 64 diseños genuinos.
También comprobó 95 perfiles aritméticos y 306.376 casillas residuales. [Registro](residuos_cortos.log).

La auditoría independiente reconstruyó 530.868 distancias en 165 perfiles. [Registro](../geometry/rev_tandas_cortas.log).
