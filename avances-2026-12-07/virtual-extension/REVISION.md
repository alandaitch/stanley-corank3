# Revisión independiente de la aplicación virtual

7 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen.** La prueba de [APLICACION.md](APLICACION.md) es válida. Si el primer grupo exterior tiene tamaño `a` y `a` divide la cantidad `M_g` de pares mixtos de cada peso de base `g`, resulta un ideal puro con la función de Hilbert buscada. La construcción reordena las incidencias de las contracciones. Su alcance es Stanley mediante una pila virtual de un eje.

## Álgebra y capacidad

Sea W la masa de una fila de contracción. En el numerador de (T(1,x)) de rango dos, al unir una clase de peso g y otra de peso b se reemplaza (-x^g-x^b) por (-x^{g+b}) y se reduce en uno la constante que cuenta clases. La diferencia es (-(x^g-1)(x^b-1)). La recurrencia de Tutte ponderada la multiplica por el factor del pivote de peso d y conserva el coeficiente uno de la restricción siguiente. La corrección (-[g]_x[b]_x[d]_x) depende del peso de base y del tipo de par, en cualquiera de sus dos orientaciones. Así la cuenta por tipo y peso preserva el polinomio aunque cambien el lugar y la etapa de las uniones. Un lugar nulo produce corrección cero.

Si `m_g=M_g/a`, las reservas mixtas necesitan `m_g≤n_g` lugares. La cota `2P_g+M_g≤a n_g` garantiza que la demanda AA restante media no supera `a/2`. Para peso de base cero, basta poner un lugar por secante ausente. Si `a=1` no hay pares AA. Si `a≥2`, el miembro izquierdo es a lo sumo dos veces la cantidad de pares ausentes. La capacidad `⌊m/2⌋` del tablero inferior se cumple por anfitrión y también en la asignación de un lugar nulo por pareja BB ausente.

Al distribuir AA de forma equilibrada, la carga mayor es a lo sumo `⌈a/2⌉`. Para `1≤t≤a−2`, el miembro derecho del corte de flujo tiene promedio por columna al menos `(a+1)/2`. Para `t≥a−1` basta la suma total. Esto incluye `a=2`; con `a=1` el tablero superior es vacío. Al reinsertar las columnas reservadas sin fichas A, la parte B es idéntica en todas las filas de pivote A. El último pivote A ya carece de fichas A y es exactamente el soporte inicial exigido al tablero inferior.

## Primera fila prescrita e inclusión

En el [lema de primera fila prescrita](RESULTADO.md), el intervalo de cargas de los huecos tiene longitud a lo sumo `⌊m/2⌋`, inicialmente y tras sumar una carga a un hueco mínimo. Para un corte de `t` huecos, violar la cota del flujo exigiría simultáneamente `2b>m−1−t` y `2a>t`, donde `a,b` son los desvíos hacia abajo y arriba del promedio. Sus dobles son enteros. La suma exigiría `2(a+b)≥m+1`, imposible. En un prefijo con h columnas prescritas vistas, terminaron al menos `h−1` huecos y se tocaron a lo sumo h. La fila i omite `i−1` huecos, por lo que cumple `h−i≤l_i≤h`.

El intercambio ante una diferencia ≥2 deja al menos la cota inferior en la fila de arriba y respeta la cota superior de la de abajo. Ante una diferencia ≤−1, ocurre lo simétrico con la cota superior de arriba y la inferior de abajo. El cambio en la suma de cuadrados disminuye salvo cuando la diferencia es exactamente −1 en todo el tramo. En ese caso mejora el desempate lineal, pues la fila superior es más larga. Las dos columnas que se intercambian existen por los valores inicial cero y final uno. Las masas de los lugares se cancelan en cada prefijo entre filas. Un testigo formal de un corte posterior propio satisface `0<l'≤l≤l'+δ<W'+δ=W`, así que sigue siendo propio tras quitar lugares nulos.

## Control independiente

[control_indep.py](control_indep.py) construye una tabla por factibilidad Z3 con el orden de las columnas libre. No usa el flujo, el suavizado ni el programa `tabla.py` del autor. Arma los monomios de cada losa, verifica contención, divisores y pureza, y calcula h contando subconjuntos generadores de copias paralelas. Para masas de hasta 14 enumera los subconjuntos de copias. Para hasta 14 puntos distintos con mayor masa enumera soportes y cuenta sus elecciones de copias por binomios. En los casos más grandes resta las selecciones no generadoras por su recta única o por su único punto de soporte.

Pasaron los 55 ideales completos, con 113.603 monomios. Se verificó h por subconjuntos de copias en 16 casos, por soportes en 23 y por rectas en 16. Hubo 34 casos con ambos grupos de exteriores no unitarios y 39 con alguna cuota de pares mixtos individual que no era múltiplo de a. [Registro](control_indep.log).

Desde la raíz, asigná a `COLA` la ubicación de `cola.py`.

```sh
python3 "$COLA" --gb 1 --nombre revisar -- python3 -B avances-2026-12-07/virtual-extension/control_indep.py --muestras 55 --consulta-ms 650 --tope-total 90
```
