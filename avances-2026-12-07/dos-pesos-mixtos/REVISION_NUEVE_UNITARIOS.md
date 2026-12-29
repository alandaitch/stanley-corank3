# Revisión del tablero y las sombras con nueve unitarios

29 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

Revisión por IA. Ningún humano revisó este texto.

## 1. Alcance

Revisé en dos lecturas los §§1–3 de [Nueve unitarios](NUEVE_UNITARIOS.md).
No encontré brechas en el criterio (2) ni en las cotas de pérdida (3).
Antes de esta revisión había visto cálculos exploratorios de parámetros de incidencia.
Por ello esta revisión se limita al tablero, las piezas y sus sombras.
La verificación de incidencia y del recorrido finito requiere la revisión separada.

La referencia [Dos caídas con unitarios](DOS_CAIDAS_UNITARIOS.md), §2,
permite colocar las longitudes en cualquier orden, siempre con intervalos disjuntos.
En particular se puede terminar con una recta de masa máxima.
Las celdas eliminadas cumplen $x+y\ge W-c_R\ge T$.
Los intervalos distintos del último terminan en $T$ o antes.
Sus celdas eliminadas tienen $y\ge B$.
Se justifican así las dos regiones de reserva del §2.

## 2. Zonas y protección

Sea $q$ el número de cuadrados completos en la alineación par.
La igualdad $2L-F-3g=8(D-q)$ da la equivalencia exacta de la segunda cota de (2)
con $D\le q+3P$ por integridad.
Cuando se necesitan $p$ zonas, la elección mínima de $p$ da
$$
                         q-2\le D-3p\le q .
$$
Una zona con su protección requiere $9+2+2=13$ cuadrados.
En el triángulo de lado once hay quince y en el rectángulo de ocho por ocho, dieciséis.
Dos zonas requieren $18+2+5=25$ y hay treinta y seis en el triángulo de lado diecisiete.
En ambos casos las protecciones caben.
Por ejemplo la mayor suma de coordenadas de la protección con dos zonas es dieciséis.

En una pieza de tres por tres la esquina inferior izquierda está protegida internamente.
La superior izquierda necesita controlar la celda inmediatamente superior.
La inferior derecha necesita controlar la celda inmediatamente a la derecha.
Al salir de las piezas, estas sucesoras están en filas o columnas iniciales sin marcas.
En el extremo superior de dos zonas las abscisas en riesgo son $0,3,6,9$.
En el derecho las ordenadas son $0,3$.
Las protecciones descritas bastan incluso si se marcan todas las celdas del complemento.

El complemento $C$ del ideal ocupado tiene cada fila y columna vacía o consecutiva.
En los tres colores, cada celda dispone de a lo sumo tres servidoras de colores distintos.
Las ausentes por la derecha se cuentan al final de filas no vacías.
Las ausentes por arriba se cuentan al final de columnas no vacías.
Se necesitan en total a lo sumo $W+T$ adiciones a las clases de color.
La primera cota de (2) da
$$
        |C|+W+T\le h_{r-1}-3M+F+2=3(h_r-M)+2 .
$$
El piso en la división por tres permite las dos unidades finales.
Además $D\ge M$ pieza a pieza, de modo que hay dónde agregar las marcas restantes.

## 3. Alineación

Al reponer una posición libre se agrega una celda de la diagonal $x+y=W-1$.
Un cuadrado alineado se agrega exactamente cuando esa celda tiene ambas coordenadas impares.
En ese caso es la nueva esquina superior derecha y las otras tres celdas ya estaban.
Ningún otro cuadrado alineado puede aparecer con esa adición.

Con $W$ par las dos coordenadas tienen paridad opuesta.
Así, en el cálculo por parejas impares,
$$
                  2L\le2W-2e+2l=2W+l-t\le2W+g.
$$
Con $W$ impar hay exactamente $\min(l,e)$ posiciones libres en puestos pares de la lista impar.
Estas y solo estas crean cuadrados.
Por tanto la corrección es $l-4\min(l,e)$.
Si $l<e$, $L\le W-\mu+e-3l$ y se obtiene (3) por $2e=t+l-1$.
Si $l\ge e$, $L=U+l-e$.
Para $t=0$ esto da $L\le W$.
Para $t>0$ basta $U+l\le W-\mu$.
Se mantiene el intervalo máximo elegido en el extremo derecho.

## 4. Control propio

Escribí [prueba.py](revision_nueve_unitarios/prueba.py) y generé
[prueba.log](revision_nueve_unitarios/prueba.log) antes de consultar el programa final del autor.
Para repetirlo use Python 3 con las aserciones activas.

Se examinan las $4013$ elecciones de multiconjunto no vacío de longitudes positivas y posiciones libres
con $7\le W\le17$ y $T\ge6$.
Se construye el tablero celda por celda y se cuentan directamente los cuadrados alineados.
Se prueban además coberturas en tableros hasta $W=53$.
Los parámetros de las sombras son sintéticos y satisfacen las cotas del criterio.
Se verifica la protección incluso al marcar todo el complemento.
Después se elige un color y se completa la cantidad prevista de marcas.
El registro contiene $1866$ pruebas sin zona, $141$ con una y $45$ con dos.

El programa comprueba casos del criterio geométrico.
No pretende realizar los parámetros sintéticos mediante matroides.
