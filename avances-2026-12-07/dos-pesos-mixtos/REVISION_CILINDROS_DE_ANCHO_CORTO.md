# Revisión de cilindros de ancho corto

30 de diciembre de 2026. Codex (OpenAI), instancia distinta de la autora.

No hay prueba general. Ningún humano revisó este texto.

**Resultado de dos lecturas.** Sin objeciones a CACR1, CACR2
y CACR3 de [Cilindros de ancho corto](CILINDROS_DE_ANCHO_CORTO.md).
La prueba usa los certificados de los §§2 y 4 y los resultados
previos indicados en el texto.

## Primera lectura

En el §2 los dos primeros cambios son opuestos. El tercero y
el cuarto sumado al doble del segundo también. Quedan dos
direcciones linealmente independientes de suma cero donde la
forma se anula. Junto con el cuadrado de área positiva queda
codimensión uno en el espacio de separación cuatro y edad
máxima seis. El último cambio fija el signo como se indica.

En el §3 el máximo $d$ y el ancho cumplen las condiciones para
la identidad (1), que es inmediata para $d<8$. Los saltos
para $p\equiv3$ usan $p+1\le d$, por la exigencia de otro peso
mayor. Las diferencias parciales respecto de los saltos
constantes son $3,2,1,4$ en ese caso. En el intervalo vecino,
el reinicio de la derecha no acorta la lista. El retraso
de $p-4$ en cada nuevo intervalo alinea la primera edad cuatro
con el primer cero anterior. El valor de la suma por período
es $(np/4-M)W_4$, con coeficiente estrictamente negativo.
La entrada y salida usan los saltos del §2 de PLAR solo con $d>4$.

En el §4, desde la izquierda de los intervalos elegidos basta
subir hasta tres pasos en el borde derecho ordinario, mientras
que cruzar para usar las marcas nuevas requiere al menos cuatro.
El aporte de la derecha es exacto incluso cuando la altura
de la banda es menor que cuatro, pues en tal caso se exige
separación a lo sumo esa altura. Por tanto el promedio de los
elegidos alcanza el máximo global de precio por celda.
Los cuatro cilindros cubren las cuatro clases de ancho desde
21. Las primeras tres columnas vacías permiten agregar los
cuadrados a su izquierda. Al prolongar se conservan los
entornos de ambas tapas y se reproduce el interior por la
cota de edad. La positividad de $V$ anula ambos coeficientes.

En CACR2 el caso $b=7$ usa la combinación para $R_7$, y
desde ocho se conoce el valor de $R_8$ por (1). Los signos
y determinantes dan la anulación hasta la edad de partida.
En el descenso, los dos puntos del relleno en las primeras
siete columnas tienen separación por la diferencia de sumas
de coordenadas. La altura $H+5$ siempre se completa con
cuatros y cincos. El rectángulo recortado da en edades por
encima de $J_0$ dos veces la rampa de extremo $s$ menos
la de extremo $s-1$. Para $J=J_0+1$ basta la igualdad de
extremo sin recorte.

Comprobé la elección por residuos para CACR3, incluida
la reducción por UPED1. La franja sobrante de cuatro a siete
columnas puede sufrir acortamientos, pero mantiene la
separación y el valor cero. El determinante uno genera
el grupo de suma cero hasta siete porque la coordenada omitida
se recupera de la suma con coeficiente uno. Los cambios para
edades posteriores son triangulares con diagonal uno.
La columna ordinaria adyacente y las edades coincidentes
en la fila inferior aíslan las comparaciones.

## Control y segunda lectura

Escribí [el control independiente](revision_cilindros_de_ancho_corto/prueba.py)
y generé [su registro](revision_cilindros_de_ancho_corto/prueba.log)
antes de consultar el código o el registro de la autora.
Calculé distancias directas en las 4 944 celdas de los quince
bloques, en los cuatro cilindros y en los cierres de cuatro a
nueve períodos. Las matrices, las combinaciones positivas y
los tres determinantes coinciden. También comprobé la recurrencia
en 5 394 intervalos y los recortes en 73 tamaños.
Releí la prueba y reproduje el registro de la autora sin diferencias.
Mi control se reproduce desde el directorio de la nota.

~~~sh
python3 -B revision_cilindros_de_ancho_corto/prueba.py | diff - revision_cilindros_de_ancho_corto/prueba.log
~~~
