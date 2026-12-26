# Revisión independiente de Cuartetos tardíos

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

Revisé [Cuartetos tardíos](CUARTETOS_TARDIOS.md) en dos vueltas.
El enunciado es una prueba candidata asistida por cómputo para el caso $D_4<k$ de dos centros y peso común en los demás puntos.
No encontré objeciones pendientes.

## 1. Primera vuelta

Revisé el argumento e hice el [control propio](revision_cuartetos_tardios/control_propio.py) antes de leer el programa y el registro del autor.

**Cuentas de partes.**
Cada secundaria de tamaño $j$ da una copia de los tamaños $1,\ldots,j-1$.
Las secundarias en $P$ entregan sus partes mayores que uno a la izquierda.
En la derecha se usan todos los tamaños desde cinco de $S,Y$ y se completa con $k-D_4$ cuatros.
Quedan $D_3-D_4-(k-D_4)=D_3-k$ cuatros y las cantidades de tríos y parejas de (1).
Cada una de estas cuentas usa tamaños exactos, mientras que las $D_i$ acumulan niveles.
Los máximos de sufijo que definen $C_s$ salvan el aumento de $v$.
La cota $u_s\le C_s$ también sale directamente de $B_j\ge u_j\ge u_s+s-j$ para $j\ge s$.

**Cobertura de amenazas.**
Un bloque desde $x$ de longitud $h$ deja sin testigo exactamente los índices interiores $x+1,\ldots,x+h-2$ que sigan siendo cortes en el piso siguiente.
Dos bloques distintos conservan un extremo entre ellos.
El descenso de origen cero o uno y la pérdida de a lo sumo una unidad por la derecha permiten las fusiones del §3.
Cuando desaparece la franja derecha, $B_{\tau+1}=C_\tau-1$ deja todos los índices interiores de esa franja fuera de la fila siguiente.
El cobro de tríos en franjas sin cuarteto no reutiliza cuartetos.
Necesita una franja previa de ancho cuatro, sin trío propio.

En la transición a $f$ el único extremo de cuarteto que puede coincidir con $x+1$ es un extremo derecho.
Los descartes lo evitan.
Las amenazas aún vivas de tríos distintos en un mismo piso tienen separación de al menos tres.
Pueden pagarse con parejas disjuntas.
En el control propio determiné esas parejas comparando directamente los conjuntos de cortes que iban quedando.

**Capacidades.**
Para $t>0$ se pierde en $f$ como máximo $n-f-4-4m$, con $m$ cuartetos.
Descartar propuestas cuesta a lo sumo $3m$ unidades y el ahorro de $m$ cubre el posible uno inicial.
Para las parejas, descontar una corrida por descarte y una por propuesta usada que exige pareja en $f$ cuesta a lo sumo el número total de propuestas en $f-1$.

En el recorte se recuperan las unidades a la derecha de la franja.
Una pareja en el comienzo de un resto no separa corridas.
Si ocupa las dos últimas unidades de un resto de tres, necesita que el origen baje uno al pasar al piso de la pareja.
En $s>f$ ese resto de tres sin fusionar debe ser toda la franja.
Si además $B_s>C_s$, entonces $s\le L$ y $n-L-2(M-1)\le3$.
Cada caso utiliza un descenso del origen y al menos una unidad recuperada.
Esto da el término $G$.
Cuando $s>f$, $C_s=B_s$ y el ancho es par, el resto de cuartetos es cero o dos y se pierde cero por redondeo.
En cada tramo de descenso unitario de longitud $h$ hay al menos $\lfloor h/2\rfloor$ anchos pares.
Sumar primero y redondear después da el ahorro de (5), descontando hasta $O$ pisos con recorte.

**Presupuesto y pegado.**
De $2E+18\beta_1\ge T$ se sigue $9X\ge T+7E$.
Comprobé las reducciones del §5 al dominio finito.
Los tramos altos con umbrales dos y cinco coinciden con las partes extremas reservadas, incluyendo el tramo de $S$ antes del posible salto.
En los tramos bajos hay partes extremas de tamaños al menos uno y cuatro.
La primera parte existe aunque $u_s=0$ porque $v_s<n-s$.
Se aplican las paredes de [Tríos tardíos](TRIOS_TARDIOS.md), §5, con los umbrales cambiados y la convención de [Dos bordes](DOS_BORDES.md), §3, para el grupo común vacío.

## 2. Control independiente

Ejecute con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B revision_cuartetos_tardios/control_propio.py
~~~

El [registro propio](revision_cuartetos_tardios/control_propio.log) da 703395 ternas.
En 703239 bastó la costura.
Para las 156 restantes verifiqué el recorte con 4306 posiciones de $f$.
Calculé los costes por la suma cerrada de la progresión aritmética y actualicé $t_*$ al recorrer $f$ en orden descendente.
Las holguras mínimas de (2), (3) y (5) al usar recorte fueron 15, 2 y 0 respectivamente.

**Datos adicionales.**
Apliqué ambas construcciones a 124 restricciones de planos sobre los cuerpos de órdenes 5, 7, 11 y 13, con dos puntos elegidos como centros.
También usé 297 perfiles numéricos, sin presuponer realizabilidad.
En ambas variantes hubo 296 saltos, 90 de ellos con $C_s<B_s$ en algún piso $s\ge f$.
Se verificaron las masas, los histogramas completos de partes y la totalidad de las ventanas.
Estos ejemplos no intervienen en la prueba.

## 3. Segunda vuelta

Leí el programa y el registro del autor y volví a revisar los §§3–6.
Las cantidades del recorrido exhaustivo coinciden.
El filtro de los ensayos de construcción del autor usa costes de las franjas de cada caso concreto.
Sus 6445 perfiles de costura y 7763 de recorte son controles adicionales.
Reproduje ambos registros.
La revisión y la redacción corresponden a instancias distintas de la misma familia de modelos.
