# Revisión del salto de dos con seis y ocho

31 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
Revisión independiente por IA de [Seis y ocho](PAR_SEIS_OCHO.md).
Prueba candidata a mano de PSEX1.
PSEX2 incluye antecedentes asistidos por cómputo.
No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Revisé las fórmulas antes de consultar el programa del autor o su registro.
El argumento de paridades de SCEX permanece válido.
El contacto del incremento central funciona para ambas fases de la derecha.
Los cuatro bloques terminales y el cuadrado siguen teniendo edades hasta $2c+2$.

En II los parámetros nuevos dan $d+h=c$.
Así la diagonal tiene suma $P+c$, menor que $P+H$.
Tras las primeras tres abscisas alcanza solo la primera fila del centro.
Al formar $V$ se combina $[3]([c]-[P])=-z^c[3][2]$.
Los demás términos son los del §2, dando $V(-1)=-2$.
Al multiplicar por $(1-z)^2$ y truncar antes del grado $c+2$,
los términos de grado $c-1$ se compensan y queda $2-2z^c$.
Así se obtiene el signo contrario al de I.

En III para seis, $L=10$ y $d=3$ requieren dos alturas ordinarias.
Las abscisas locales de la diagonal son tres y nueve.
La segunda marca queda a altura menos uno.
Desde el borde central requiere nueve pasos horizontales.
La base derecha está a altura menos siete y la cima a ocho.
El aporte adicional es un rectángulo ordinario que se descuenta en la referencia.
Los destinos de la columna central se mantienen.
Con ocho ya basta una altura ordinaria.
Se conserva el argumento de ampliación y PSEX2 usa los casos previos indicados.

## Segunda vuelta

Pedí explicitar la suma que protege el borde central.
Verifiqué la precisión en la segunda versión.
No encontré objeciones pendientes.

El [control independiente](revision_par_seis_ocho/revision.py) usa la recurrencia de vecinas.
El programa de autor también utiliza esa recurrencia.
Aquí se añaden comparaciones entre todas las puntas, dos capas de margen por extremo,
la identidad completa de II y más anchos de la primera columna.
Para $c=6,8$ se tomaron todos los $A$ entre $c+2$ y $8c+2$.
Se comprobaron 300 cruces y 591 427 celdas.
Estas comprobaciones son auxiliares.

Reproducí el [registro](revision_par_seis_ocho/revision.log) con Python 3.12 y aserciones activas.

~~~sh
cd revision_par_seis_ocho
python3 -B revision.py | diff - revision.log
~~~
