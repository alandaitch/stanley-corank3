# Revisión independiente de la caída final

25 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Revisé el enunciado y las cotas antes de leer el programa del autor.
Usé la [nota de diferencias](DIFERENCIAS.md), §§2 a 4.
Supuse $r\ge1$, $\Delta_{r-1}\ge0$ y $\Delta_r<0$.
El §3 cubre $\Delta_r\ge0$.
El §4.2 cubre cualquier peso mayor que dos.

Para $s\le10$, usé el [corolario D](../../avances-2026-11-30/diez-clases/RESULTADO.md).
Para $e\le5$, usé el [resultado sobre cinco exteriores](../RESULTADO.md), §1.
La cantidad de puntos exteriores no supera su masa.
Ambas referencias usan cómputo.
No repetí esos cómputos.

**Cobertura a mano.** Sean $H=h_{r-1}$, $J=2h_r-H$ y $m=n-3$.
El tablero $B$ tiene $H$ celdas.
Sean $u,v$ sus cantidades de columnas y filas, respectivamente.
Tenemos $u\le e$ y $v\le m$.
Para cada color $c=i+2j\pmod3$, tomemos las celdas de ese color.
Agreguemos todas las celdas sin cubrir por esa selección inicial.
La celda, su vecina derecha y su vecina superior tienen colores distintos.
Cada vecina ausente exige agregar la celda para un color.
Hay una ausencia hacia la derecha por fila.
Hay una ausencia hacia arriba por columna.
Las tres selecciones suman $H+u+v$ celdas, contando repeticiones.
Cada selección recupera $B$ al aplicar $T$.
Podemos agrandar la menor hasta $h_r$ celdas si
$$
 h_r\ge\left\lfloor\frac{H+e+m}{3}\right\rfloor.
$$
Esta condición equivale a $H+3J+4\ge2(e+m)$.

**Conteo a mano.** Desde ahora, $s\ge11$, $e\ge6$ y todos los pesos son uno o dos.
Sean $b=n-s$ y $K=\max_L w_L$.
Si $K=2$, (1) da $\Delta_r=n-2>0$.
Así, $K\ge3$.
Liste $\lambda=w_L-3$ para cada $w_L\ge4$.
Sea $X=K-3$, incluso para la lista vacía.
Entonces $e=m-X$ y $\sum\lambda\le m$ por (1).
Dos rectas distintas comparten a lo sumo un punto.
Sus masas suman a lo sumo $n+2$.
Las dos partes mayores suman a lo sumo $m-1$, si existen.

El numerador del §2 da
$$
 H=\binom{m+1}{2}-\sum\binom{\lambda+1}{2}.
$$
Sean $b_L$ los dobles de $L$ y $f_0$ las rectas sin dobles.
Por (5),
$$
 J=f_0+b-1-\sum_{b_L>0}(b_L-1).
$$
Si $b=0$, vale $J\ge0$.
Si $b\ge1$, cuente los pares de dobles por recta.
Cada $b_L-1$ con $b_L>0$ no supera $\binom{b_L}{2}$.
La suma no supera $\binom b2$.
Cada aporte positivo exige $w_L\ge4$ y no supera $\lceil\lambda/2\rceil$.
Por tanto,
$$
 J\ge\max\left\{-\binom{b-1}{2},\ b-1-\sum\lceil\lambda/2\rceil\right\}.
$$

## Verificación a mano del margen

Esta verificación evita enumerar particiones.
Conserva las dos referencias previas por cómputo.

Defina $L=H+3J-2(e+m)$.
Basta $L>-6$ porque $L$ es par.
Ponga $D=\sum\binom\lambda2$ y $Y=\max(3,X)$.
Tenemos
$$
 H\ge\binom m2-D,\qquad
 J\ge b-1-m+D/Y\quad (b\ge1).
$$
Para la segunda cota use $\binom\lambda2\le Y\lfloor\lambda/2\rfloor$.
Si $X\ge1$, separe una parte máxima.
Las demás suman a lo sumo $e$.
Cada una vale a lo sumo $\min(X,e-1)$.
Resulta
$$
 2D\le m(X-1)-e(X-e+1)_+.
$$
En particular, $H\ge em/2$.
Para $X=0$ esta última desigualdad sale de la fórmula exacta.
Además $m\ge8+b$.

- Si $b\le3$, tenemos $J\ge-[b=3]$.
  Luego $L\ge m-12-3[b=3]\ge-4$.
- Si $b=4$, tenemos $m\ge12$ y $J\ge-3$.
  Con $e\ge7$, sale $L\ge3m/2-23\ge-5$.
  Con $e=6$, la cota de $D$ da $H\ge6m-33$.
  Sale $L\ge4m-54\ge-6$.
  Para $m=12$ no hay igualdad en la cota de $D$.
  Exigiría sumar seis usando solo cincos.

Queda $b\ge5$, luego $m\ge13$.
Al combinar las cotas, $D$ lleva el coeficiente $3/Y-1\le0$ en la cota inferior.

- Para $X\le3$, el coeficiente se anula.
  Sale $L\ge m(m-15)/2+12\ge-1$.
- Para $X\ge4$ y $e\ge7$, use $2D\le m(X-1)$.
  Resulta $L\ge(e-7-3/X)m/2-2e+12$.
  Con $e\ge8$, reemplace $X$ por cuatro y $m$ por trece.
  La expresión resultante crece con $e$ y supera $-6$ desde ocho.
  Con $e=7$, use $m/X\le13/6$.
  Sale $L\ge-21/4$.
- Para $e=6$, use $X=m-6$ y $2D\le X(X-1)+24$.
  Sale $L\ge(5m-87)/2+36/(m-6)$.
  Esta expresión crece desde $m=13$, donde vale $-41/7>-6$.

Así queda verificada la desigualdad en todos los casos indicados.

## Control independiente

Ejecuté [recorrido.py](revision_caida_final/recorrido.py) con Python, sin optimización.
El [registro](revision_caida_final/registro.txt) contiene los conteos.

- Controlé los 3506 tableros con hasta 21 celdas, incluido el vacío.
  Verifiqué las tres sombras y la suma de los tamaños.
- Para $11\le n\le32$, recorrí 108154 pares de tamaño y partición.
  Incluí la partición vacía para cada tamaño.
  Usé todos los $0\le b\le n-11$.
  Revisé 2012441 casos, incluso valores incompatibles con los pesos.
  Con $2b\le n$ quedan los 1624036 casos de la nota.
  Para la partición vacía, también probé la cota $e_0=n-2$.
  Redondeé la cota de $J$ hacia arriba según la paridad de $H$.
  El margen mínimo $L+4$ fue cero.
  Solo hubo igualdad para $n=11$ y $n=15$.

Los controles no requieren realizar las particiones por matroides.
El conteo a mano incluye todas las particiones necesarias.

## Lectura de la nota

Comprobé las cuentas de [la caída final](CAIDA_FINAL.md), §§1 a 7.
Para $n\ge33$, al quitar la parte mayor quedan como máximo $e$ unidades.
Así $J\ge-e$, incluso con lista vacía.
Insertando $2H\ge e(n-3)$, recuperé $2L\ge(e-4)(n-13)-40$.
El §6 coincide con el control independiente.
Sugerí explicitar la incorporación simultánea de todas las celdas sin cubrir.
La primera vuelta no detectó errores.

## Segunda vuelta

Verifiqué la incorporación simultánea en el §3.
Revisé la reducción previa de los lazos.
Comprobé la referencia a la prueba manual.
Leí el [programa del autor](control_caida_final.py) después del control independiente.
La recursión incluye cada partición una vez.
Comprobé las cotas y ambos redondeos.
Repetí la ejecución y comparé la salida con [el registro](caida_final.log).
Coincidieron línea por línea.
La segunda vuelta no detectó errores.
