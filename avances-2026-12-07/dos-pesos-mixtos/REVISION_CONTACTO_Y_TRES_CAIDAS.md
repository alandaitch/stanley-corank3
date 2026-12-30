# Revisión de Contacto y rectángulos para tres caídas

29 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

Revisé [la nota](CONTACTO_Y_TRES_CAIDAS.md) en dos vueltas. No encontré
una brecha. En el §2 sugerí explicar por qué hay un unitario en la rama
del comienzo especial, aclaración incorporada por el autor.

## 1. Contacto y retiro

La sustitución $d=r-k$ da $n-d-1=k+2$ en Diferencias. Con el peso del
centro al menos igual a ese umbral, (2) de esa referencia deja solo los
excesos de las transversales con pesos truncados. El truncamiento de una
clase en una transversal conserva el exceso estricto si hay otra clase.

Verifiqué la serie del tablero por el criterio de Marcas, incluido el
desplazamiento por todo el peso del centro. La esquina de cada rectángulo
asignado domina a la celda, y el contacto impone sumas de coordenadas no
decrecientes en los dos sentidos positivos. Por ello ninguna marca de un
rectángulo distinto puede acortar la edad asignada. En el caso de dos
rayos excepcionales se pueden copiar las listas sobre todo el penúltimo,
porque una transversal encuentra a lo sumo una clase del último. El único
contacto pendiente con $b=2$ y partes de hasta cuatro se arregla omitiendo
cortes de la misma paridad, uno por posible falta. El comienzo corto
solo se requiere con $s_*\equiv1\bmod4$, cuyo total impar exige un unitario.
Así la parte corta existe, aun cuando todos los doses se usen en partes de
cuatro. La cantidad de posiciones interiores de la paridad elegida alcanza
para omitir exactamente los $d$ cortes necesarios.

Para masa transversal a lo sumo cinco, los pesos tres y cuatro están en
un único rayo si existen. La distancia de una celda de sus columnas a la
esquina asignada no supera la mínima distancia horizontal de salida. Tras
el retiro basta mantener ese rayo primero si subsiste. El primer término
de cada transversal afectada ya está realizado y el resto coincide con
la serie de la transversal restringida. El orden modificado por paridad
del §4 permite prescribir ese primer rayo.

## 2. Cuentas y piezas

Recalculé las contribuciones de las transversales por el numerador de (1).
Para masa cinco cada una usa dos unidades de $C$ y una edad tres.
El término de $P$ en $C$ se suma a una pareja de dobles ya incluida en
$D$, de modo que $C\ge2N_3$. Se recuperan $M,S$ y la paridad de $S$
por el área. La fórmula de $L$ corresponde a los cuadrados completos,
incluidos los que cruzan de una masa impar a otra. Cuando hay un número
impar de masas impares se puede reservar la primera con signo negativo y
elegir los menores valores restantes para los signos positivos.

Contrasté las dos cotas de (8) con (3). En la primera se descuenta a lo
sumo $2U/3$ por $6E+4Q$. La combinación con pesos $15/17$ y $2/17$ da
el margen para $z\ge17$. En el tramo intermedio basta comprobar $a=3$ y
$z=2$, y los extremos de la cuadrática en $a=z$, de 3 a 16. En el caso
$m=1,z=2$ cada unitario que participa en transversales $122$ usa dobles
distintos en ellas. Con $e\le5$ queda $2d_3-2e-12\ge0$ al comparar la
última cota de $B$ con $G-2d_1$. Esto cubre también el caso de primer
rayo prescrito.

El recorte por tres columnas y cinco filas pierde a lo sumo $8G$ celdas.
Para (10) la segunda desigualdad se reduce a $A_E\ge41G$ porque
$N_3\le C/2\le A_E/8$ y $x\le3G/8$. Al reservar $x$ rectángulos de seis
cuadrados se obtienen siete unidades de $C$ en cada uno y se genera la
necesidad de dos dominós adicionales. La identidad de área deja
precisamente $2(M+2x)+S$ celdas. El esquema cubre los restos módulo cuatro.
En el caso especial de una sola edad tres con $C=2,3$, el complemento de
la pieza pequeña dentro de cuatro por cuatro admite los tres dominós y
la suelta. Junto con la unidad de $S$ de la propia pieza hacen falta dos
sueltas además de las iniciales. Las cotas sobre $U$ del texto bastan.

## 3. Comprobación independiente

Escribí el [programa](revision_contacto_y_tres_caidas/prueba.py) antes de
leer el del autor. El [registro](revision_contacto_y_tres_caidas/prueba.log)
cubre 96 010 contactos de dos rayos finales, 23 307 con inicio especial,
y las siete piezas con o sin marcas exteriores. Para construir ejemplos
completos usé tres rayos de un unitario y veinte dobles cada uno, retirando
distintas cantidades de emparejamientos de dobles en las transversales
$122$. Así se prueba la igualdad en el umbral de 82. En cinco rayos de
21 unitarios ensayé una transversal de masa cinco, con y sin otra de
masa cuatro. Con centros de pesos uno y siete se reconstruyeron 26 ideales
a partir de las marcas y se cotejaron 3178 coeficientes. Se usan 45 632
maximales y se llega a $x=20$.

También reproduje el registro del autor y revisé su control. Ambos son
accesorios a la demostración a mano.

~~~sh
python3 -B revision_contacto_y_tres_caidas/prueba.py | diff - revision_contacto_y_tres_caidas/prueba.log
~~~
