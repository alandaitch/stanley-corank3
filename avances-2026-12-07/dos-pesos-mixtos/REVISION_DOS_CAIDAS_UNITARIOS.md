# Revisión de dos caídas finales con al menos cuarenta puntos unitarios

29 de diciembre de 2026. Segunda instancia de Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera lectura

Revisé [Dos caídas finales](DOS_CAIDAS_UNITARIOS.md).
La demostración es a mano.
La hipótesis de pesos a lo sumo dos interviene tanto en las diferencias finales como en la franja añadida.
La desigualdad sobre los cuatro exteriores se usa en $s\ge4$.

Pedí precisar en el §6 que se construye el tablero para una recta $A$ de máximo número de unitarios elegida de antemano.
El intervalo correspondiente debe quedar a la derecha siempre que tenga longitud positiva.
Es el dato que permite reponer la franja.
Además, en el caso de retirada el máximo es único, pues las demás rectas no superan $v+1\le7$ unitarios.

## 2. Comprobación de la prueba

Las primeras diferencias se obtienen hasta el grado $n-3$ sin contribución de los términos de puntos.
Restar el doble de la primera caída a la última da $W$ más la suma de
$(w-2)_+-2(w-3)_+$ por recta.
Cada sumando vale uno en masa tres, cero para dos o cuatro y $4-w$ por encima de cuatro.
Así $g\ge0$.
El término de grado uno al invertir da $F=3h_r-h_{r-1}$.
Con $J=2D+g$ resulta $2(h_{r-2}-4D)=F+3g$.

Las piezas triangulares recortadas tienen abscisas disjuntas y grado mínimo $W-c_L$.
El último intervalo de longitud $c_A>0$ elimina todas las columnas desde la abscisa $k$.
La suma de las diferencias entre longitudes consecutivas de filas es a lo sumo el ancho.
Las parejas de filas, en particular, pierden a lo sumo el ancho más la altura al formar cuadrados.
Una última fila impar sin pareja aporta solo su longitud a esta cota.

Una selección inicial de cuadrados cerrada hacia abajo en la cuadrícula ocupa un ideal de orden.
En el complemento $C$ cada sucesora no disponible queda fuera de $B$.
Por ello las tres opciones de color requieren en total, además de $|C|$, a lo sumo una adición por fila o columna.
Los cuadrados pierden exactamente una celda cada uno en la primera sombra, sea cual sea el color elegido y aun después de añadir marcas.
En efecto, la celda que falta no puede recibir servicio de fuera de su cuadrado.
Se puede agrandar la selección porque $|C|-(h_r-D)=g$.
La segunda sombra da todo el tablero y en cada grado inferior basta truncarlo por el grado.

Para el caso indirecto puede emplearse desde el principio $F<2(W+\min(k,W))$.
En cada unitario la suma de las masas de sus rectas es $n-1+f_p$.
Así se obtiene el factor tres del §4.
Al sumar los descuentos sobre todos los unitarios se pierde a lo sumo $aW$.
Sobre $A$ se pierde a lo sumo $a(W-k)+k$.
Estas dos cuentas sucesivas implican $v<12$ y $k<3W/11$.
Entonces $v<4(W+k)/(W-k)\le7$.

Si falla (6), se llega a $k<40$ con $a\ge34$ y $v\le6$.
La función $34(s-2)-16s+4-\binom{s}{2}$ es cóncava y vale $2$ y $101$ en $4$ y $22$.
La contradicción en todo el intervalo da el doble requerido.
En la retirada se pierde exactamente una recta de masa cuatro por cada doble exterior y una de masa tres por unitario exterior.
La variación de la contribución de $A$ se compensa con la de $W$.
En particular $D'=D-z$.
Si $z>0$ se conservan al menos $b-1$ rectas de masa al menos cuatro distintas de $A'$ por un doble exterior, lo que asegura $D'\ge0$.
La primera sombra de las marcas trasladadas puede entrar en la fila superior de la franja añadida.
Todas las celdas que deben faltar en esa sombra están en la fila inferior de la franja y sus dos sucesoras están protegidas.
La reposición da las cantidades solicitadas.

## 3. Control independiente y segunda lectura

Antes de consultar el programa original escribí [otro control](revision_dos_caidas_unitarios/prueba.py).
Calcula el numerador completo por incidencias e invierte las tres diferencias.
Genera geometrías con una recta grande y geometrías con varias rectas obtenidas sin reutilizar parejas.
Elige los cuadrados por columnas, reordena los intervalos y las piezas de la franja y calcula ambas sombras.
Comprueba el cierre del tablero y todos los grados para cada estado recursivo.
No usa una enumeración de todas las geometrías.

De $81$ geometrías se aplicó el control a las $80$ que pasaron las condiciones del perfil.
Fueron $65$ retiradas y $145$ verificaciones de tableros, según [el registro](revision_dos_caidas_unitarios/prueba.log).
Se reproduce con Python 3.12 y aserciones activas.
También repetí el control del autor sin diferencias.

En la segunda lectura confirmé la precisión de inducción en el §6 y las identidades de recuento.
No encontré otras objeciones.
