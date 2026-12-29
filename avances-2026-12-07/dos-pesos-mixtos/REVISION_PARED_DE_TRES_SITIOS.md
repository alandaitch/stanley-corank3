# Revisión de la pared de tres sitios

29 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

Revisión por IA. Ningún humano revisó este texto.

## 1. Dictamen

Revisé [Una pared de tres sitios](PARED_DE_TRES_SITIOS.md).
En la primera vuelta encontré una errata en la recíproca del §3.
Al sustituir la familia local, la octava masa positiva es $n-l-h=x+y$.
La séptima negativa es también $x+y$.
Las cuatro masas sobrantes en ambos lados son $x+w,y+z,x+y,w$.
La versión inicial ponía dos veces $w$, lo que solo vale en la pared.

En la segunda vuelta confirmé la corrección y repetí ambos controles.
No encuentro una brecha en la prueba local ni en la cota del salto.
El resultado trata una solución aislada en una fibra concreta.
Otras soluciones pueden atravesar la pared.
No da una obstrucción general a Stanley.

## 2. Comprobaciones de la prueba

En $U_{3,4}$ hay seis rectas de tamaño dos y tres rectas por punto.
El coeficiente superior es $1-4+6=3$.
Al invertir la variable y multiplicar por $t^n$,
el numerador pedido se convierte en $t^n-P_*-3$.
Al desarrollar los siete productos de los mínimos se obtiene por otro lado $t^n-P-3$.
El signo de la constante es el mismo.

Las dos comparaciones libres son $d$ frente a $g$ y $b$ frente a $h$.
Para cada elección, los órdenes restantes de los tres ejes se conservan localmente.
El control simbólico del §3 verifica la identidad (2) en las cuatro ramas.
Si hay empate coinciden las especializaciones.

Las masas positivas en la referencia son todas al menos $u$.
En cada lista negativa seis términos caen en los tres intervalos inferiores.
Del lado pedido son dos copias de cada uno de $x,y,z$.
Del lado de las cajas aparecen por pares
$$
 (f,n-a-v-i),\qquad(a,n-l-h-f),\qquad(b,h).
$$
Los tres intervalos son disjuntos porque $p,r,s$ son distintos.
Por tanto cada par queda determinado con repetición, sin elección de emparejamiento.
Además, la mayor masa de referencia $s+u$ es estrictamente mayor
que cada entrada negativa y aparece una sola vez por lado entre las positivas.
Se obtiene así $\max(d,g)=x+y$.
Sustituyendo primero $b=h=z$, luego $a=y$ y $f=x$,
se deduce $i=w$, $g=x+y$ y $\min(d,g)=w$.
Esto exige $x+y\ge w$ e impone $d=w$, incluso con igualdad.

Las sumas de coordenadas fijan los sitios restantes.
La familia obtenida es continua hasta la pared.
Se puede achicar el entorno de pesos para que su imagen quede en el entorno de sitios.
Se deduce existencia y unicidad por ese lado.
La solución inicial es aislada en su fibra.
Una curva continua contenida en esa fibra que empieza allí debe permanecer allí,
pues el punto es abierto y cerrado relativamente a la fibra.

Para la referencia $(2,3,4,5)$, mover solo $x$ hasta $1/10$ mueve $n$ hasta $1/10$.
Cada entrada de (2) usa a lo sumo tres coordenadas además de $n$.
Los mínimos y máximos también se mueven a lo sumo $1/10$.
Los intervalos cerrados de radio $4/10$ alrededor de enteros distintos son disjuntos.
El argumento incluye los extremos, dando desplazamiento estrictamente mayor que $k/10$.
La desigualdad se conserva al reordenar los sitios y permutar simultáneamente los ejes.

## 3. Control independiente

Escribí [prueba.py](revision_pared_de_tres_sitios/prueba.py)
y obtuve [salida.log](revision_pared_de_tres_sitios/salida.log)
antes de leer el código del autor.
Se ejecuta con Python 3 sin módulos externos y sin la opción de optimización.

La primera parte usa exponentes que son vectores enteros.
Representan formas lineales en generadores independientes.
Se expanden los productos de inclusión y exclusión, imponiendo únicamente los órdenes por eje.
Se verifican las cuatro ramas de (2) en siete variables.
También se comprueban ambas familias en cuatro variables,
incluyendo las cuatro masas sobrantes con sus multiplicidades.

La segunda parte evalúa los numeradores enteros en $128$.
Esto es exacto para detectar igualdad aquí.
Los siete productos aportan a lo sumo $7\cdot8=56$ unidades de coeficientes absolutos.
El numerador pedido aporta a lo sumo $1+6+8+3=18$.
El valor absoluto de cada coeficiente de la diferencia es menor que $128$.
Si la evaluación se anula, reducir módulo $128$ obliga a anular el término constante.
Dividiendo y repitiendo, se anulan todos los coeficientes.

Se examinaron $13977$ ternas de sitios para $81$ variaciones de los cuatro pesos con $k=10$.
Se examinaron otras $25273$ y $259743$ para $k=20,30$ variando solo el primer peso.
Se hallaron respectivamente $26,3,4$ soluciones, todas las previstas en las cajas consideradas.
Para los pesos variables se comprueba también que la fórmula propuesta esté dentro de la caja.
Estos recuentos ilustran la afirmación, cuya prueba incluye sitios reales.
