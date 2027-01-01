# Revisión independiente de Pulsos de ancho arbitrario

30 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Examiné [PLAR1](PULSOS_DE_ANCHO_ARBITRARIO.md) y preparé un
[control](revision_pulsos_de_ancho_arbitrario/prueba.py)
sin leer el programa ni el registro del autor. No encontré objeciones.

* En el §2, las marcas separadas verticalmente al menos $a$
  preservan los triángulos iniciales en cada intervalo. En la
  entrada y salida del período, el mayor salto auxiliar de
  $a+1$ da edad de borde a lo sumo $a$, admisible para $b>a$.
  En el caso límite $b=a$ no se necesita ningún pulso para (1).
  Los dos signos anulan el valor en cada
  $(z^{aj}-1)R_a$. Sumando las traslaciones se obtiene (1).
* Para (3), el número de cuadrados ordinarios laterales está
  acotado solo por los parámetros de la lista de ICRF1 y el
  número de copias interiores crece linealmente en $M$. Los
  marcos compatibles permiten sumar sin acortar edades.
  En el argumento por compacidad se normaliza en el dual del
  espacio de empates del grado fijado. El múltiplo $t_0$ garantiza
  un valor fijo en $R_{t_0}$ al normalizar $W_a=-1$. Si las
  normas crecieran sin cota, al reescalar a norma uno el límite
  se anularía en ese vector interior.
* En el §4, el término de grado $p+h$ se cancela en el desarrollo
  de (5) antes de aplicar el funcional. Para la primera fila de
  parámetros quedan los índices $(q+1)a,(q+1)a,l,2a,qa-r$ y para
  la segunda $qa-r,l-a,(q-1)a,a,(q-1)a$. La suma contiene
  $F(l-a)-F(l)$ y la diferencia de los valores en los múltiplos
  crece a lo sumo linealmente por (4). Sale la cota inferior de
  (6) con el signo indicado.
* Para las dos colocaciones, la marca baja no sirve al rectángulo
  tras el recorte. Hacia la derecha la marca de altura $a$
  cubre la zona de pie a la que no llega la baja. El mayor
  desplazamiento allí es menor que $4a$. La siguiente, a altura
  $a+l$, ya tiene suma mayor que la esquina alta. En las copias
  apiladas la parte derecha conserva intervalos de altura $l$
  salvo la banda inicial. En la parte izquierda las primeras
  marcas de la copia siguiente están al menos $a$ filas por
  encima del borde, cuya edad no supera $a-1$. Por ello las
  copias y la banda final son compatibles.
* En el §5 el comienzo desplazado usa el cero de la vecina.
  Su único salto entre marcas consecutivas en una misma columna
  activa es todo el período. La desigualdad final contradice (6)
  con una constante suficientemente grande. En el §6, la
  anchura del recorte largo es $a+1$ contando ambas abscisas.
  Las marcas de los bloques de ancho $2a-1$ quedan a su izquierda.
  La primera marca alcanzable de la banda superior tiene suma
  al menos $3a+H+1$. Los índices $p,h$ en (5) quedan en el
  tramo anulado, y el descenso desde $F(J+2)=0$ prueba todos
  los ceros de (7), incluso si el último tramo tiene una sola edad.

El control compara directamente todas las marcas alcanzables
en el cilindro para separaciones de dos a nueve y calcula por
sucesoras los bloques finitos. Comprueba 1 136 períodos y 108
bloques, con 7 753 062 celdas en total. Comprueba las identidades
de recorte con 36 elecciones de coeficientes enteros y la zona
alta de 36 piezas del §6.

## Segunda vuelta

Leí el programa de la nota y cotejé las fórmulas y los límites
de las familias ensayadas. Reproduje los dos registros sin
diferencias. No encontré objeciones adicionales. El enunciado
es de anulación de funcionales y presupone los resultados
candidatos citados. No afirma generación del retículo entero.

El [registro independiente](revision_pulsos_de_ancho_arbitrario/prueba.log)
se reproduce dentro de la carpeta del control.

~~~sh
python3 -B prueba.py | diff - prueba.log
~~~
