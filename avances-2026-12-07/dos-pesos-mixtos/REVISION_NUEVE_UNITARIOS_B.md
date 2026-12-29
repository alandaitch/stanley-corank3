# Revisión de Nueve unitarios, §§4–6

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. No hay prueba general. Ningún humano revisó este texto.

## 1. Alcance y primera vuelta

Revisé los §§4–6 de [Nueve unitarios](NUEVE_UNITARIOS.md). Tomé del §2 la colocación del intervalo máximo a la derecha y el criterio (2), y del §3 las pérdidas de paridad en (3). Esos dos apartados tienen otra revisión. No encontré una brecha en la inducción, las cotas de incidencias ni la cobertura de los parámetros de los §§4–6. Es una prueba candidata asistida por cómputo.

### La retirada de un doble

La cantidad de cortes que no corresponden a $A$, sumando sus longitudes, está acotada por $K=\min(k,W)$. Para $v=0$ un grupo exterior de al menos dos puntos sobre un doble de $A$ da masa al menos seis. Para $v>0$ un grupo que no cueste una unidad necesita una pareja de unitarios exteriores. Cada pareja puede afectar a un único doble de $A$. Así se justifica el umbral (4).

Si $v=0$ en la retirada, tenemos $a\ge9$, $z\ge6$ y $b\ge z+1$. En el otro caso $a\ge2$, $k\ge6$ y $b\ge k+1$. De ahí $a+2b-6>k$ y $a+b-2\ge6$ en ambos casos. Tras retirar el punto se mantienen la recta máxima, el número mínimo de exteriores y la hipótesis de tres o más dobles. Si $z>0$ se tiene $(b-1)z\ge k$ en las dos ramas. La estimación de $D'$ agrupa los $(b-1)z$ pares por sus rectas fuera de $A$. Cada grupo con $i$ dobles de fuera tiene un doble en $A$ y da al menos $2i-1\ge i$ a la suma requerida. Así $D'\ge0$. Si $z=0$ se conserva $D$. El uso del §6 de Dos caídas con unitarios solo requiere reponer la franja sobre el intervalo fijado, que sigue siendo el único máximo.

### Las cotas del §5

La cuenta de parejas mixtas da $\sum i j=ud$, sumando sobre todas las rectas. Las incidencias unitarias suman $F+u$. Al restar y excluir $A$ resulta exactamente la identidad de $F$ utilizada. Para $i\ge3$ y $c_R>0$, el cociente de $i(j-1)$ por $c_R$ vale $i/2-i(i-2)/(2c_R)$, creciente en $c_R$. Se puede acotar por la evaluación en $B$, aunque $B$ no corresponda al mismo número de unitarios. Cuando $c_R=0$ el producto a descontar no es positivo.

La segunda y tercera cotas usan los grupos de exteriores vistos desde unitarios de $A$. Cada grupo ahorra su tamaño menos uno. Las dos estimaciones del ahorro son válidas aun cuando todos los puntos del grupo sean unitarios. La cuarta usa el descuento con signo $w_A-4$ y la quinta lo reemplaza por su parte positiva. La última cuenta cada incidencia de un unitario fuera de la contribución de $A$. Si hay dos o más unitarios en la recta, las parejas ordenadas bastan para cubrir sus incidencias. Si hay solo uno y no es una recta de masa tres, hay al menos dos dobles y se gasta al menos una unidad de corte.

## 2. Recuento independiente

Escribí [prueba.py](revision_nueve_unitarios_b/prueba.py) a partir del texto antes de abrir el programa del autor. Se reproduce con las aserciones activas y sin dependencias adicionales. Usé Python 3.12.16. [Registro](revision_nueve_unitarios_b/prueba.log).

~~~sh
python3 -B revision_nueve_unitarios_b/prueba.py
~~~

Para $z\ge112$ calculé simbólicamente las pendientes después de sustituir cada extremo de $b$ como función afín de $z$. Usé fracciones exactas y evalué en $112$. Las 1426 elecciones de $(u,a,\text{extremo})$ dan 2850 comprobaciones ordinarias porque se exceptúan dos primeras desigualdades. Para $u=9,a=5$, si $B\ge22$, la diferencia de $f$ con $2W-B-2$ es $B-22$. Para $1\le B<22$ comprobé con fracciones exactas que la mejora del coeficiente por 228 supera 22. Se cubre el intervalo entero de $B$ independiente del valor de $z$.

Para $z<112$, llamemos $F_0$ al mayor de los cinco techos y pongamos $X=K+v(2a+v-2)$. La condición inicial equivale a
$$
 F_0\ge \max\left(W+K-2,
   \min\left(2(W+K)-7,\left\lceil\frac{2(W+K)-7+3X}{4}\right\rceil\right)\right).
$$
Esto se deduce de $F_0+3\max(0,F_0-X)=\max(F_0,4F_0-3X)$. Para $v\ge6$, una vez $a+2b\ge4$ queda $K=k$ constante al variar $b$. Las cinco expresiones inferiores crecen con pendientes $v,v,v,v,2v/3$, todas al menos cuatro. El término derecho crece a lo sumo cuatro. Por tanto usé bisección en $b$ y conté el intervalo de éxitos por su longitud. Para $v\le5$ revisé cada $b$ directamente, igual que para $a+2b<4$.

En el refinamiento enumeré primero los contenidos de una posible recta máxima y agrupé por masa, tomando el mínimo de las cotas de $F$ de las alternativas admisibles. Apliqué también la mejora del coeficiente de la primera cota. Para $W$ par, usar $g$ inferior en ambos miembros es válido porque $3g-\min(2T,g)$ es creciente. Para $W$ impar, si $B$ o $W-K$ es impar, hay necesariamente una longitud impar al menos de ese tamaño. El caso sin longitud impar está cubierto al admitir el máximo con cero en el exceso sobre $2W$.

| Parte del recuento | Cantidad |
|---|---:|
| Tuplas iniciales | 18 964 932 |
| Pasan la primera condición conjunta | 18 956 883 |
| Requieren refinamiento | 8049 |
| Tuplas con una masa máxima admisible, contando la masa elegida | 338 526 |
| Verificadas sin zonas | 337 219 |
| Requieren una zona | 1305 |
| Requieren dos zonas | 2 |

Los dos casos que usan ambas zonas con estas cotas son los siguientes. No se afirma que existan geometrías que alcancen esos parámetros.

| $u$ | $a$ | $z$ | $b$ | $B$ | $F$ inferior | $g$ inferior | $T$ | $2L$ superior |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 9 | 5 | 22 | 0 | 18 | 94 | 0 | 31 | 126 |
| 9 | 5 | 23 | 0 | 20 | 97 | 0 | 31 | 130 |

En ambos $T\ge17$. La cota de dos zonas cubre el déficit respectivo de 25 y 26.

## 3. Segunda vuelta

Comprobé la redacción revisada para $B<22$. La diferencia con $5/2$ es al menos $15/44$ para todos los términos de (6) en este caso, incluido el término constante uno. El producto con $228$ supera $22$.

Corregí un error de mi primer control que dejaba fuera una tupla del refinamiento. Había usado la bisección en $v\ge3$ suponiendo que el umbral combinado crecía a lo sumo dos. La rama $2(W+K)-7$ puede crecer en cuatro. Tras comparar con el recorrido directo del autor restringí la bisección a $v\ge6$ y recorrí explícitamente los valores menores. La corrección afecta solo al programa de revisión. Volví a ejecutar tanto el programa del autor como el mío y comprobé ambos registros. Los recuentos coinciden y las condiciones se verifican sin excepciones pendientes en los §§4–6.
