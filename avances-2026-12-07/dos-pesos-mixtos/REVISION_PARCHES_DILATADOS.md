# Revisión de parches dilatados

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera lectura independiente

Revisé [Parches dilatados](PARCHES_DILATADOS.md), §§1–6, antes de consultar su programa o registro.
El criterio es suficiente en las hipótesis enunciadas.
No encontré objeciones.

**Perfiles y piezas.**
Una forma independiente de calcular el perfil es añadir un punto de masa $a$ cada vez.
Si la masa previa era $s$, se agregan todas las sumas $x+y$ con $0\le x<s$ y $0\le y<a$, una vez por pareja.
El resultado coincide con el perfil de §2.
Al agrupar unitarios la resta corresponde solo a las parejas internas.
En la cuadrícula superior de las parejas, una marca tiene suma de coordenadas al menos $qb-2$ relativa al origen de la cuadrícula.
Para el triángulo de una pieza individual, las marcas en la diagonal tienen suma exactamente $qb-2$.
Las barras adicionales empiezan a marcar en suma $qb-1$ o más.
Por tanto las bandas inferiores conservan su perfil también en este caso.
Las posiciones horizontales de las marcas garantizan el perfil de cada barra, aun junto al triángulo.

**Reserva.**
La fórmula de $C$ descuenta exactamente $R_i(g_i\bmod b)$ celdas de una banda grande.
En ausencia de conversiones este resto no supera la cantidad de pares de unitarios con un miembro en ese rayo y otro en un rayo posterior.
Los pares así descontados son distintos.
En las bandas chicas todas las masas pesadas posteriores caben en el ancho múltiplo de $b$ porque su suma ya es múltiplo de $b$.
La prueba de $C\ge T$ es correcta bajo la hipótesis indicada.

**Contactos.**
En $y_0$ los intervalos suprimidos son iniciales.
Si se suprimen barras verticales, también son iniciales dentro de su banda residual.
Toda barra vertical conservada solo tiene a la derecha barras de igual altura hasta alcanzar su marca.
Para un camino que parte de un borde superior dentro de los anchos alineados, una marca alineada cuesta al menos la distancia horizontal hasta la columna congruente con $b-1$.
Desde el borde derecho, si se sale por la derecha, la primera columna de marcas alineadas cuesta $b$ pasos.
Al salir del ancho conservando el mismo valor de $P_y$, la última barra horizontal asegura el margen.
Al descender $P_y$ por primera vez, se entra desde abajo en una banda grande estrictamente posterior a $y_0$.
Durante sus $b$ primeras filas solo puede haber marcas residuales en la última.
Esto incluye la transición desde una banda chica.
Por tanto un camino mixto de salida tampoco acorta las edades.
En los dos tableros simples basta que todo borde de salida tenga edad a lo sumo uno.

**Capacidades.**
El costo en intervalos para las piezas de ancho múltiplo de $b$ es
$$
 (2+1/b)D+(K-1)D/b+(K/b-1)D=(2K/b+1)D .
$$
Las barras interiores en las piezas sueltas requieren además $S_b$.
La merma de los perfiles simples es a lo sumo $bD$ por marcado de celdas unitarias, $3(K-1)D$ por estantes y $K^2$ por el corte entre tableros.
Esto da exactamente las reservas de (1).
En el ejemplo del §6, entre dos filas con $j$ columnas pesadas comunes quedan $4b-4+2j$ parejas mixtas y al menos $b(b-1)$ parejas de unitarios.
Las dos cotas numéricas se cumplen ya en $m=92$ y se mantienen al aumentar $m$.

## 2. Segunda lectura y controles

Preparé un [programa independiente](revision_parches_dilatados/control.py) con [registro](revision_parches_dilatados/control.log).
Antes de mirar el programa del autor verifiqué 2.142 parches individuales o emparejados con $3\le b\le9$, $1\le q\le6$, incluyendo las barras.
Recalculé por recorridos de la cuadrícula las distancias hasta las marcas.
Después armé cuatro ejemplos del §6, con $m=92$, $b=3,4$ y columnas pesadas fijas o cíclicas.
Usé la escalera de cada recta para el objetivo, la enumeración de todos los intervalos de reserva y el histograma completo de edades del tablero.
El mayor tablero tuvo 507.825 celdas y el máximo observado de barras verticales conservadas fue 413.

En segunda vuelta comprobé el §7 y el código del autor.
Su prueba de conversiones, la zona de bandas pequeñas y el corte de una barra vertical complementan los casos anteriores.
Reproduje su registro y el mío sin diferencias.
Los controles concuerdan con el enunciado.
