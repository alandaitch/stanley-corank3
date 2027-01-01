# Revisión de la interpolación de histogramas de cualquier altura

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera lectura

Revisé [la nota](INTERPOLACION_GENERAL.md) antes de consultar los programas del autor.
Verifiqué los siguientes puntos.

- La palabra fija cumple la condición de estados incluso con bajadas del hueco porque éstas requieren subidas del estado inicial.
- Las diferencias no nulas de los precios de letra son distintas como diferencias orientadas. El residuo módulo $2m$ determina $a-b$ en el intervalo de enteros entre $1-m$ y $m-1$. La suma queda determinada después.
- En la cara inferior se pueden contar las longitudes posibles incluso con todos los desempates a la vez. Para la letra $a$ el primer puesto posible de la copia $j$ y el último posible de la copia $j+1$ distan uno más la cantidad de otras copias con precio en el intervalo cerrado. Por cada índice distinto de $j,j+1$ hay como máximo una de esas copias sumando sobre las letras. Los intervalos de letras distintas son disjuntos.
- La separación de pendientes tiene los signos indicados. En un extremo inferior la dirección positiva es factible, por lo que se busca una pendiente no positiva. En el extremo superior se busca la inversa. El reemplazo por palabras compatibles conserva todos los conjuntos en los cortes utilizados, que son los únicos que cuentan para el coste y las pendientes.
- En un índice de mínimo negativo el principio de mínimo discreto da igualdad de ambos vecinos con ese mínimo. Se llegaría al borde fijo cero.
- La selección por flujo sólo necesita totales por índice de copia. Los márgenes por letra se fijan después de obtener una solución entera, por separado en cada clase de precio.
- Entre filas vecinas como máximo una clase puede tener selecciones distintas. Esto sigue siendo cierto para los prefijos nuevos luego del ajuste binario. Cuando una fila termina justo en el límite de dos clases su selección entera ya es única.

## 2. Variante por flujo de coste mínimo

Doy otra demostración candidata a mano de los pasos de interpolación y selección.
Se emplean los estados, el hueco $d_r$, los precios de letra $u_a$, las hipótesis (1) y (2)
y las colas $X_j^*$ de la nota. Se evita la optimización sobre palabras.

Use fuentes $r$ de oferta $d_r$ y destinos $k=1,\ldots,H$
de demanda $b_k=X_{k-1}^*-X_k^*$.
Por cada letra $a$ ponga una arista de capacidad uno y coste $2u_a$ de cada $r$ a cada $k$.
Añada aristas de $k$ a $k+1$ de coste $-1$ sin cota superior.

**Factibilidad.** Existe incluso un flujo sin usar las aristas añadidas.
Las demandas $b_k$ son no crecientes.
Para cualquier conjunto de $j$ destinos la demanda es a lo sumo
$$
  \sum_{k=1}^j b_k=\sum_r d_r-X_j^*\le\sum_r\min(d_r,jm).
$$
Para $j=H$ usamos la cota sobre $\max d_r$.
Estas son las desigualdades de corte. En efecto, al dejar ese conjunto
del lado del sumidero, se elige para cada fila entre pagar su oferta
y pagar las $jm$ aristas que la unen a esos destinos.
Los destinos restantes pagan su demanda hacia el sumidero.

Tome un flujo entero de coste mínimo. Todas las aristas añadidas llevan
a lo sumo la oferta total, por lo que se puede usar como capacidad una unidad más.
La existencia de un óptimo entero se sigue del flujo entero inicial y de cancelar
ciclos negativos con aumentos enteros en la red residual hasta que no queden.
El coste es entero y acotado por abajo. Sin ciclo negativo no hay mejora,
pues la diferencia con otro flujo se descompone en circulaciones residuales.

Desde un origen auxiliar unido a todos los nodos por aristas de coste cero,
tome las distancias residuales $\pi$.
Las aristas añadidas dan $\pi_k-\pi_{k+1}\ge1$,
con igualdad si se usan, por la arista inversa.
Las copias de precio
$$
                            2u_a-\pi_k
$$
seleccionadas en la fila $r$ cuestan a lo sumo $-\pi_r$ por las aristas inversas.
Las no seleccionadas cuestan al menos ese umbral.
Por tanto cada fila elige un prefijo de precios con posibles desempates distintos.

Sea $F_j$ la cantidad de copias seleccionadas de índice mayor que $j$
menos $X_j^*$. Por conservación, $F_j$ es el opuesto del flujo añadido de $j$ a $j+1$.
En particular $F_j\le0$, con $F_0=F_H=0$.
Si $F_j<0$, la diferencia de precios de las copias $j$ y $j+1$
de una letra vale uno. Al dividir todos los precios por dos,
la cuenta de intervalos de la primera lectura da a lo sumo $W$ entradas de valor $j$,
aunque cada fila desempate por su cuenta.
Por (1) de la nota y las segundas diferencias se tiene
$2F_j\ge F_{j-1}+F_{j+1}$.
Un mínimo negativo se propagaría hasta un extremo. Así $F=0$.

La selección ya es entera y tiene los totales por nivel.
Falta el ajuste de cada clase de precio por el lema binario,
exactamente como en el §5 de la nota.
Se obtienen los estados pedidos.

## 3. Control independiente

[Programa](revision_interpolacion_general/control.py) y [registro](revision_interpolacion_general/control.log).
Usé Python 3.12 y NetworkX 3.6.1 con aserciones activas.

Para $n=5,6,7$, $H=2,3,4,5$ y anchos de uno a cuatro, enumeré los estados
y guardé en cada etapa los histogramas realizables entre cada par conectado.
Para los extremos conectados comparé (2) con la pertenencia al conjunto
de histogramas, limitado a los objetivos que cumplen (1), la cuenta total y la masa.
En alturas cuatro y cinco la muestra de este tamaño es trivial, como indica el registro.

El segundo control usa el flujo de §2.
Tomé alturas de dos a ocho, $m=H+1$ y los huecos de cero a $mH$,
con una segunda muestra que además los recorre en orden inverso a continuación.
Las frecuencias pedidas son iguales para los $H+1$ valores.
Las catorce pruebas comprueban la ausencia de flujo añadido,
los precios residuales y la selección de prefijos por fila y por letra.
Este control termina antes del ajuste binario.
No se usa cálculo finito en las pruebas.

## 4. Segunda lectura

Releí la versión completa con el §6 y revisé los controles del autor
después de terminar mi programa.
Reproduje ambos registros. La enumeración adicional por filas en alturas cuatro
y cinco sí tiene soluciones no triviales.
En cada paso su fórmula de la fila anterior resta la diferencia de saltos
del par de prefijos consecutivos.
El programa de caminos aumentantes verifica también la conservación de márgenes
y los prefijos de la tabla después del ajuste binario.
El autor comprobó con ese programa y una lectura independiente la variante del §2 de este informe.
No quedan objeciones.
