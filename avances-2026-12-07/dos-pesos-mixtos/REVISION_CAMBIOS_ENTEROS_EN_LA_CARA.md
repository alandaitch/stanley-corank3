# Revisión de Cambios enteros en la cara de separación arbitraria

30 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Revisé [la nota](CAMBIOS_ENTEROS_EN_LA_CARA.md).
El teorema se sostiene como candidato a mano.
El alcance es la generación por cambios locales sobre una lista
finita de patrones, con ambos signos disponibles.

### Cambios y cotas

En el borrado del §2 los desplazamientos de una celda al origen
tienen ambas coordenadas menores que $a$ y no dominan $(s,r)$.
Cuando $j\ge s$, el máximo de $i+j+r$ es
$(s-1)+(a-1)+r=2a-2$. Cuando $j<s$ e $i<r$ el máximo del
segundo camino vuelve a ser $2a-2$. Para el tercero, si $i<s$
la cota se reduce a $3s-2\le2a-2$, válida por $s\le2r$.
El caso $i\ge s$ usa $j<r$.

Para las filas alternadas el contacto más ajustado es desde una
alta a la baja de índice inmediatamente superior en la fila
siguiente. La suma de los dos avances es $a-r+h-v_i\ge a$.
Recalculé las cuatro cotas de distancia sobre los rectángulos
locales. Los dos extremos que usan una baja tienen una unidad
libre cuando $v_i\ge2$.

Para el traslado en $(-i,-j)$ la zona que pierde el origen como
destino único tiene $a(a+1)-2r$ celdas. Se quita un rectángulo
de $r$ por dos en grado inicial $2a-r-1$. La zona donde mejora
la edad es la fila $y=1$ con $0\le i<a$. La marca de la fila
inmediatamente superior mejora la de la fila cero exactamente
desde $i=r$. Sumando las dos contribuciones obtuve (2).

Los cambios de $v$ consecutivos conectan los índices de cada
paridad por diferencias de paso dos. Si $a$ es impar, $a-2$ es
impar y el enlace tiene coeficientes $-1,1$.
Si $a$ es par, el cambio adicional suma $-1$ en la clase par
y $1$ en la impar, incluso cuando $a=4$. Se obtienen todas las
diferencias enteras, sin introducir denominadores.

Para $b=2a-1$, al usar altura uno en los índices impares la
separación de la baja trasladada respecto de su alta derecha
permanece válida. De los dos posibles incrementos al nuevo máximo
solo sobrevive $(-(a-1),-(a-1))$. Para $b\ge2a$ el único
incremento al nuevo máximo corresponde al extremo inferior
izquierdo de la celda fundamental anterior. La eliminación de
esas coordenadas, en orden decreciente, tiene diagonal uno.

### Control independiente

Preparé y ejecuté [un programa propio](revision_cambios_enteros_en_la_cara/prueba.py)
antes de leer los controles del autor.
El [registro](revision_cambios_enteros_en_la_cara/prueba.log)
se reproduce con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B revision_cambios_enteros_en_la_cara/prueba.py
~~~

El programa obtiene por congruencias las marcas de cada patrón.
En cada operación de cota $b$ calcula directamente las distancias
antes y después sobre $[-b,b]^2$, con marcas en $[-b,2b]^2$.
La caja incluye todas las celdas que pueden cambiar por la
operación y todas las marcas a distancia a lo sumo $b$ de ellas.
En la lista de cambios uso las coordenadas libres $0,a,\ldots,B-1$.
El máximo común divisor de los valores absolutos de los menores
máximos da el índice del subretículo generado.
Para $3\le a\le14$ y $2a-2\le B\le2a+3$ dio uno en los
72 casos. Se comprobaron 161 operaciones.

## Segunda vuelta

Releí la precisión sobre la altura de la marca alta a la derecha
del origen. Verifiqué la fórmula del cambio en la versión final
y la eliminación de las dos paridades. Después revisé el programa
del autor. Usa las recurrencias de distancias en una caja con
margen suficiente y otra comprobación constructiva de la
generación, restando combinaciones enteras. Reproduje su registro
con 4 440 vectores corregidos. Los controles son auxiliares.
No encontré objeciones pendientes.
