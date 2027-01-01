# Revisión de tres columnas iguales

31 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
Prueba candidata a mano revisada por IA. Ningún humano revisó este texto.
No hay prueba general.

Revisé [Tres iguales](TRES_IGUALES.md), TIG1, en dos vueltas.
Desarrollé un control propio sin consultar programas ni registros del autor.
También contribuí al diseño de las operaciones $A_j,B_j$.
La revisión matemática y el control usan las fórmulas locales de FPUX.

## Primera vuelta

### Fases y contabilidad

En las dos posiciones finales, IFC seguida de IAL resta uno a la segunda fase.
Suma uno a la tercera.
En las dos primeras, IAL de monto uno siempre admite contacto derecho.
En efecto, la condición pide $p+h\ge p$ con $h\ge1$.
Así se controlan las tres posiciones conservando su suma.
Los errores son cero porque las anchuras coinciden.
Los tramos ordinarios llevan hasta las bases prescritas mediante una traslación suficientemente alta.
Tras recuperar las fases nulas, las tres alturas admiten una extensión común.
Esta extensión añade solamente referencias ordinarias.

### Operaciones de una fila menos

Para $r=j+1$ la diagonal tiene una marca en $(p+r,c)$.
Las esquinas de las bases tienen sumas $p+r$ y $2p$.
Ambas sumas quedan debajo o al nivel de $p+r+c$.
La segunda desigualdad usa $r\ge1$.
La esquina derecha rebajada tiene suma $2p+c+r-1$.
Supera a la marca intermedia en $p-1=c$.

El rectángulo de abscisas $p+r+1,\ldots,2p$ pierde
$z^{c+r-1}[p-r]$ frente a la variante sin rebajar.
Las otras $r$ abscisas de la derecha pierden $z^c[r]$.
La suma es $D_j$, pues el grado $c+r-1$ aparece dos veces.
La altura total baja de $2c$ a $2c-1$.
Así el error es $-V_j$.
Para $r=c$ la izquierda queda inmóvil.
La identidad de la variante se reduce entonces a
$[c]^2+[2c]+z[c]^2=2[p][c]$.
Los contactos siguen valiendo en ambos extremos $r=1,c$.

### Operaciones de una fila más

En la primera columna activa la marca $(c,p)$ cubre $[c][p]$.
La franja superior aporta $[p][c]$ por la esquina propia.
Faltan las edades $c,\ldots,2c$ en la última abscisa.
El único cambio necesario consiste en sustituir $2c$ por $c+j$.

Para $j=0$ la marca $(2p-1,1)$ hace exactamente esa sustitución.
La columna siguiente pertenece a la pareja terminal.
Su propia cuenta es la identidad anterior de $2R$.
Para $j=1$ basta la esquina ordinaria $(2p,1)$.
En los dos casos el siguiente destino a la derecha tiene suma al menos $3c+3$.
Para $j\ge2$ el intercambio de alturas aporta la marca $(2p+j-1,1)$.
La esquina siguiente $(2p,1+c)$ cumple esa misma cota.
La esquina propia de la primera columna tiene suma $3c+2$.
Por tanto permanecen intactas las otras edades.

Detecté una errata en las cimas declaradas para $j\ge2$.
Las bases $1-c+r,1-c$ y cimas $1+c,1+r$ sumaban $3c$ filas nuevas.
El argumento contabilizaba $2c$.
Pedí tomar cimas $1,1+r$ y dejar $(2p,1+c)$ para la continuación ordinaria.

## Segunda vuelta

La versión corregida usa esas cimas y explicita la siguiente esquina ordinaria.
La pareja final aporta $2R$ con error cero.
El paso completo tiene error $V_j$.
El enlace para $j\ge2$ solo se exige con las fases iniciales indicadas.
El ajuste previo usa $k$ copias de $B_0$.
Estas copias permiten cualquier suma inicial mediante la columna libre.
El mismo argumento funciona para $A_i$ y $A_0$.
Por tanto la construcción de $D_j-D_i$ cubre incluso $3\mid c$.

Las cuentas dan los empates de las edades inferiores a $c$ al sumar los tramos.
La cantidad total de marcas es el coeficiente constante del histograma.
Cada marca aporta a lo sumo $i+1$ celdas de edad $i<c$.
La igualdad fuerza los triángulos internos y disjuntos.
Las cotas de edad se leen en los histogramas de cada operación.
Los márgenes ordinarios aíslan las concatenaciones.

Las $c$ copias de $A_0$ o $B_0$ dan ambos signos de $cD_0-R$.
$cD_0-R$ tiene coeficiente constante $-1$.
Después de ajustarlo, los empates iniciales eliminan los grados inferiores a $c$.
Las diferencias $D_j-D_i$ generan el retículo restante por suma cero.
No encontré objeciones pendientes a TIG1.

## Control reproducible

El [programa](revision_tres_iguales/control.py) reproduce
el [registro](revision_tres_iguales/control.log) con Python 3.12 y aserciones activas.

~~~sh
cd revision_tres_iguales
python3 -B control.py | diff - control.log
~~~

Verifiqué $2\le c\le20$ y todos los índices $0\le j<c$.
El cálculo cubre 418 operaciones y 287 964 celdas interiores.
Usé mínimos de las edades vecinas superior y derecha.
Verifiqué también tres capas ordinarias a cada lado de los cambios.
Comprobé la separación de todas las marcas por diferencias de coordenadas.
El control compara cada coeficiente del histograma con la fórmula prescrita.

Para $A_j$ calculé la pareja terminal.
Para $B_0$ añadí a la derecha una columna ordinaria de fase uno.
Esta columna no ofrece atajos.
Su esquina de altura uno supera en suma a $(2p,1+c)$ por una unidad.
Las demás esquinas tampoco mejoran los caminos ordinarios.
Por tanto quitar esa columna conserva la cuenta de la pareja terminal.
El argumento a mano protege la columna ordinaria izquierda para cualquier fase.

El control auxilia la revisión de las identidades locales.
La demostración del retículo usa los argumentos generales de fases y concatenación.
