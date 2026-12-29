# Revisión de Ajustes de las dos sombras

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## Primera lectura y correcciones

Señalé que, cuando el corte máximo es impar y hay cortes pares, poner
todos los impares al principio impediría dejar a la derecha un máximo.
La nueva versión contempla en ese caso poner los pares al principio.
Si $W$ es impar, los pares iniciales tienen altura impar y aportan su ancho
a $L$ por dominós horizontales. Al final sus alturas son pares y aportan
su ancho por caídas verticales entre columnas de una pareja. La segunda
precisión también se incorporó al texto. Con $W$ par en cualquiera de las
dos posiciones esos bloques dan solo cuadrados completos.

Las fórmulas de $L$ y de $\sigma$ resultan de agrupar las columnas antes de
reponer las libres. Cuando $W$ es par, cada pareja mixta pasa de un tamaño
impar a uno par en un cuadrado. Las demás parejas dejan un cuadrado de
tamaño impar. Cuando $W$ es impar, las libres en posiciones pares completan
cuadrados de tres, y las demás originan cuadrados de uno. Se obtiene la
misma expresión de $\sigma$ que en (3).

## Piezas y criterio

Los cuadrados incompletos de dos celdas son dominós por clausura del tablero.
La cantidad mínima usada en el §3 suma $N_1+N_2+2N_3$, que coincide con
$(L+F_0)/3$. Los tres rectángulos tienen respectivamente $8,19,41$ marcas
con primera sombra de tamaño triple y segunda sombra completa.
Ninguno tiene marcas sobre los bordes con coordenada local nula.
Las únicas sucesoras externas relevantes están en una de las dos franjas
de protección y ninguna requiere la esquina superior derecha exterior.

Desarmar un cuadrado borra una celda de edad dos y agrega una marca.
En el primer régimen los rectángulos de seis por seis elevan en tres
las edades dos y bajan en uno las marcas. En el otro, las piezas grandes
realizan los cambios opuestos en una o cinco unidades. Así el número de marcas
fuera del conjunto que se completa al final es $D-4p$ o $D+4p$, según el caso.
La segunda desigualdad de (6) permite completar sin sobrepasar el tamaño
de ese conjunto y la primera deja espacio para las marcas necesarias.
El valor de $p$ de (7) cumple la primera siempre que $F\ge F_0+4$.

## Segunda lectura

El presupuesto de cortes fuera de la recta de más unitarios es a lo sumo
$k-l$, aun si esa recta tiene coste cero. La estimación por parejas mixtas
de (9) cubre también las rectas sin dobles, cuya contribución $i(j-1)$
es no positiva. Para siete unitarios y $a\le4$, cada corte impar con tres
unitarios gasta tres de las 21 parejas, dando a lo sumo siete excepciones
al ahorro unitario. En (10), cada nuevo unitario después de tres no
colineales aumenta la suma de $\max(i-1,0)$ al menos en dos por sus
rectas hacia los anteriores. La corrección de paridad solo la incrementa.

Para $T\le7$ hay al menos cinco unitarios frente a una recta con al menos
$d-1$ dobles, lo que da la cota indicada de $F$. En el caso $D>q$ la
cota $\lceil W/16\rceil$ cabe en la primera columna o en las dos primeras
según el tamaño de $T$. En el caso $D\le q$ que requiere ajustes, (10)
fuerza $l>t$ si $p>0$ y (8) garantiza $8p\le g$. Las estimaciones de área
dan $D\ge6T+12$ desde $W=66$. Para $T=33$ el límite inferior obtenido
con $WT/2$ ya deja un margen de $3/8$. Las franjas de cada columna se
calculan con los extremos derecho y superior, sin la esquina común.
En los casos de $41$ a $56$ las tres franjas de números de unidades
alcanzables se juntan porque $m\ge6$. Con los ajustes de paridad
incorporados no encontré brecha.

## Control independiente

[Programa](revision_ajustes_de_sombras/prueba.py) y
[registro](revision_ajustes_de_sombras/prueba.log).
Verifiqué las piezas, 6178 listas de cortes y libres, y las capacidades
para 393 valores de $T$. Con Z3 se revisan las cotas de incidencias
agregadas y los redondeos en los dos regímenes, sin imponer un máximo
a $d$. Son controles auxiliares. Después de escribirlos consulté el
programa original y reproduje el registro sin diferencias.
