# Revisión independiente de Suavizado por colores

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera lectura a mano

Revisé [Suavizado por colores](SUAVIZADO_POR_COLORES.md) con
[Interpolación general](INTERPOLACION_GENERAL.md) y el criterio de
[Reparto global](REPARTO_GLOBAL_DE_INCREMENTOS.md).

La equivalencia del §1 sigue de los cortes por niveles. En §2 señalé la necesidad
de distinguir los prefijos de incrementos de los estados tras sumar $A$ al
usar los coeficientes de desempate. Se precisó que los dos objetivos usan
prefijos de incrementos. En el par de filas tratado la igualdad de la suma
cuadrática exige, para cada prefijo, dos enteros que difieren en a lo sumo uno.
El menor coeficiente debe recibir entonces la unidad impar. Ninguna otra fila
cambia de valor. Este argumento da exactamente las pendientes pedidas.

En §3 la capacidad grande deja siempre una arista residual hacia el índice
siguiente. Un flujo auxiliar positivo da la arista de vuelta, así la diferencia
de precios es uno. Para cada índice ajeno a ese par, la distancia entre
precios restringe las diferencias pares a un intervalo de largo uno.
El código de las letras distingue la pareja orientada. De aquí se controla
el número de longitudes de prefijo incluso para filas que desempatan de
maneras distintas. En un mínimo negativo de $F$ se tiene
$c^{\rm observado}_{g,j}-c_{g,j}=F_{g,j-1}-2F_{g,j}+F_{g,j+1}\le0$.
Los dos vecinos vuelven a ser mínimos. Los valores de borde cero descartan
ese mínimo negativo.

El ajuste final por empate conserva las sumas de cada copia.
La restricción de un prefijo global al conjunto de letras de un empate es un
prefijo en su orden inducido. Con dos valores consecutivos de hueco que
difieren a lo sumo en uno solo hay una clase capaz de cambiar. Esto prueba
la validez para cualquier intercalación fijada de los colores.

En §4 el borrado certifica todos los cortes simultáneamente. La columna de
base cero puede representar rectas diferentes en filas diferentes. Basta
la cota del número de entradas positivas simultáneas. Cada centro real
da una columna de su base, pues las rectas incidentes solo comparten el
centro. Reordenar columnas de la misma base y repartir sus incrementos
conserva el multiconjunto de las partes incluidas las de incremento cero.
En la última fila solo quedan las bases positivas, en el orden fijado.
Así se puede elegir precisamente el orden que permite la inclusión de la
proyección del certificado de los centros de rango tres.

## 2. Control propio y segunda lectura

Preparé dos programas independientes antes de consultar el del autor.
Se ejecutan con Python 3.12 y aserciones activas.

- [Alcance](revision_suavizado_por_colores/alcance.py) y su
  [registro](revision_suavizado_por_colores/alcance.log) enumeran estados
  intermedios por orden de grupos y por orden de columnas. El registro
  indica las alturas y anchos ensayados. Para $2\le n\le5$ se toman todos
  los pares de estados comparables y desde seis hasta ocho solo el par
  inicial nulo y final $r$. De 11.584 pedidos, 8.650 cumplen los cortes y
  todos admiten el paso por estados de §2 en cada orden. De ellos 472
  satisfacen la abundancia de §3 y se verifican sus 2.622 combinaciones
  con órdenes de columnas por enumeración de histogramas alcanzables.
  Hay 119 con alguna entrada de al menos dos, de los cuales 91 mejoran la
  condición uniforme $n-1$.
- [Centros](revision_suavizado_por_colores/centros.py) y su
  [registro](revision_suavizado_por_colores/centros.log) emplean tres
  centros independientes de pesos distintos y cuatro exteriores. Las
  parejas exteriores son tres emparejamientos, de cada uno se asignan
  cero, una o dos parejas al centro respectivo. En los 972 casos, incluidos
  los seis órdenes, se verifican por enumeración de celdas el cierre hacia
  abajo, la pureza y la serie calculada aparte por soportes generadores.

En la segunda vuelta comprobé la corrección del §2, los §§3 y 4 completos
y el control del §5. Reproduje los tres registros, el del autor con
NetworkX 3.7. Sin objeciones pendientes. Los controles no intervienen
en las demostraciones.
