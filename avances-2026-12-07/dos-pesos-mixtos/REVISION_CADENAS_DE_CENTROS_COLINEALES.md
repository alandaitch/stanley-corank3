# Revisión de Dos cadenas de centros colineales

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Instancia distinta de la autora. Ningún humano revisó este texto.

## 1. Cuenta de particiones y traslado

Revisé [Dos cadenas de centros colineales](CADENAS_DE_CENTROS_COLINEALES.md).
El truncamiento en cuatro conserva la diferencia del §1. Si un peso baja en uno, las rectas que lo contienen reducen el descuento total en $f_p$, mientras que el sumando inicial y el de punto pierden en conjunto $f_p$. Después de descontar $A$ quedan a lo sumo $b's$ unidades aun cuando $A$ pese menos de cuatro. El escalamiento da (1) para $b\ge2$.

En el §2, (1) da $T\ge(u-4)s+H+2\delta$. La suma de las dos paridades visibles y dos veces el mínimo de $p_i+z_i$ es a lo sumo $2(p_U+p_V)+z_U+z_V$. Si $H\ge6$ basta porque $4+H/3\le H$. Los tres valores de $H$ positivos menores que seis dejan una sola parte larga. En el caso $H=0$ con $s$ impar cada partición inicial necesita al menos un uno. La cadena permite sustituir doses al revés sin cambiar los cortes anteriores. En la excepción de $2j+1$ treses el único tres oculto refina uno de los $j\ge1$ treses visibles, junto con los unos usados para las demás subdivisiones.

En el §3 el fallo de (4) fuerza $B=e=g=0$. Cuando se intercambia una parte larga por unos, la siguiente fila puede obtener esa parte de otra igual o mayor. En consecuencia cada fila posterior sigue refinando la anterior. Si falta espacio en el lado libre y hay un lado activo, (3) solo deja a lo sumo una unidad de exceso sobre los mínimos de los dos lados. Una parte adicional requiere al menos tres. Por eso al poner un cono en el vértice los demás quedan en el lado opuesto. El caso sin lados activos y con $d$ anchos uno necesita $d\ge7$ por la cuenta de parejas. La potencia de $Z$ en los dos generadores adicionales es entonces al menos dos.

## 2. Control independiente

Escribí y ejecuté [prueba.py](revision_cadenas_de_centros_colineales/prueba.py) antes de ver el código de la autora.
El [registro](revision_cadenas_de_centros_colineales/prueba.log) recoge 8278 perfiles para $1\le s\le10$ y $3\le u\le10$. Las composiciones se representan por subconjuntos de los cortes internos y el refinamiento por inclusión. Se comparan por recurrencia los perfiles admitidos y los generados por una cadena de longitud $u-1$ y una fila. Es un control finito.

Para seis ejemplos numéricos con dieciséis pares de pesos cada uno, se generan los maximales y se desciende por divisores hasta grado cero. Los 96 vectores coinciden con la serie calculada desde las masas de rectas y las incidencias en puntos, incluidos pesos mayores que cuatro. Se cubren el traslado, el núcleo vacío y el caso de los dos generadores adicionales. Se permiten parámetros sintéticos. No se exige que cada ejemplo provenga de una matroide.

## 3. Segunda lectura

Revisé de nuevo el §4 y la transferencia de una fila de unos. Al cambiar de eje, los exponentes transversales de las capas anteriores son menores que $va$ y $bs$. Los cubre el primer corte de la nueva escalera incluso si $g=0$. Al refinar en el mismo eje, cada corte se traslada en $a$, preservando el exponente en $Z$. El polinomio de las capas reparte las contribuciones de las partes con un único factor porque todos los centros pesan lo mismo. El traslado de unos solo cambia la lista combinatoria de particiones y mantiene ese factor.

Después de la prueba independiente reproduje el registro del programa de la autora con Python 3.12.16 y aserciones activas. Usa también el programa de Tres unitarios colineales. No encontré una brecha en la demostración candidata a mano.
