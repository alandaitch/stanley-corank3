# Revisión del ciclo de cuatro enlaces

31 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
Prueba candidata a mano revisada por IA. Ningún humano revisó este texto.
No hay prueba general.

Revisé [Cono de tres anchos](CONO_DE_TRES_ANCHOS.md) en dos vueltas.
Usé un programa propio sin consultar el programa ni los registros del autor.
Tomé como antecedentes AETE1 y las fórmulas locales de FPUX y FRVX.

## Primera vuelta

### Cierre vertical

La altura ordinaria añadida puede variar por columna.
Después del ciclo, cada columna ha crecido un múltiplo de $c$.
Se completa cada crecimiento hasta el mismo múltiplo $H$, usando rectángulos ordinarios.
Se dejan márgenes ordinarios largos, también en la unión entre períodos.
Sus fases no tienen por qué coincidir.

La referencia por período es $(H/c)R$.
Cada error empieza en grado al menos $c+1$ porque los anchos son $c+1,c+2$.
El histograma del período conserva los empates hasta distancia $c-1$.
Con $H>4c$ cada marca del cilindro aporta como máximo $j+1$ celdas de edad $j<c$.
Los empates fuerzan que sus triángulos sean completos y disjuntos.
Las fórmulas de las piezas acotan las edades por $2c$.

En los márgenes, los rectángulos ordinarios contienen sus propios triángulos.
Al cortar por sus bases, los triángulos no cruzan los cortes.
Los rellenos de TOCX permiten completar las alturas independientemente por columna.
No hace falta una cota asintótica sobre el ancho en esta aplicación de RMEX.
Los efectos de los contactos quedan acotados al crecer el número de períodos.
Esto permite distintos órdenes de anchos y cualquier suma inicial de fases.

### Identidad en los residuos

En cada orden de la pareja terminal se puede empezar con diferencia arbitraria.
La ida y la vuelta dan desigualdades opuestas, luego $f(r)+f(-r)=0$.
En el orden $x,p,p$ la pareja final admite todo ajuste de suma fija.
En efecto, IFC seguida de IAL resta una unidad a su primera fase.
El coste del ajuste es nulo porque ambas columnas tienen el mismo ancho.

Para el enlace $a\to b$ la segunda fase pedida es $b-\tau$.
Al terminar vale $a-\tau$, por lo que el regreso usa la misma operación.
Para $S=2a+b$, los extremos $a+i,b+k$ del cuadrado permiten elegir $\tau=ip$.
En efecto, $2(a+i)+(b+k)-S-2ip$ tiene residuo $k$.
Con $k=0,1$, el contacto se verifica en ambos sentidos por (1).
Esto incluye las coincidencias de residuos cuando $c=2,3$.

Los montos sucesivos son $r,-r-1,r,1-r$.
Por imparidad, el coste del recorrido opuesto cambia de signo.
Obtenemos $2f(r)=f(r-1)+f(r+1)$ para cada residuo.
Sobre los reales, una primera diferencia constante y periódica de suma cero es nula.
Así $f(r)=f(0)=0$.
Las diferencias de los $U_r$ generan todas las diferencias de monomios requeridas.

## Segunda vuelta

Volví a revisar la normalización y las sustituciones del extremo derecho.
Después de descontar el segundo múltiplo del área, la referencia por fila es $3M/c$.
No se presupone que siga siendo cero.
La capa de anchos $c,c+2,c+2$ pierde una celda de edad $c$ conservando tres marcas.
Por tanto $\beta\ge0$.

Los tres reemplazos de una columna tienen respectivamente una, dos y dos marcas.
Sus cantidades de celdas de edad $c$ son $c+1,2c-1,2c+2$.
En la segunda pieza, la primera marca impide contarla como predecesora de la segunda.
El borde superior admite la distancia vertical hasta la copia siguiente en cada caso.
La última redacción también explicita esta comparación para el ancho $x$.
Las marcas de los reemplazos no mejoran las edades de las columnas conservadas.
Al comparar con $M/c$ se deduce $0\le\beta=M/c\le M/(2c)$.
Así $\alpha=\beta=0$.

La separación de conos se aplica en dimensión finita, restringida al subespacio de cambios.
La densidad de un cono convexo en todo ese subespacio implica igualdad.
AETE1 permite cualquier peso fuera de la terna y exige al menos seis exteriores.
No encontré objeciones pendientes a CRTX1.

## Control reproducible

El [programa](revision_cono_de_tres_anchos/control.py) reproduce el
[registro](revision_cono_de_tres_anchos/control.log) con Python 3.12.

~~~sh
cd revision_cono_de_tres_anchos
python3 -B control.py | diff - control.log
~~~

* Verifiqué 641 592 enlaces orientados para $2\le c\le400$, con todos los residuos.
* Construí períodos físicos para $2\le c\le13$ con todos los montos iniciales.
  Fueron 180 ciclos terminales y 180 cuadrados orientados.
  Usé 4 992 operaciones no triviales.
  Calculé directamente las distancias en 13 791 007 celdas de períodos.
  Comparé los histogramas con la referencia más el error previsto en cada grado.
* Para $2\le c\le30$ controlé los tres reemplazos en 3 462 658 celdas.
  También controlé ambos signos de $Q_c-cQ_0$ en 1 495 356 celdas.
  En este último control usé la capa de anchos $c,c+2,c+2$ para el signo negativo.
  Para el positivo usé dos cuadrados de lado $p$ repetidos junto a la tercera pieza.

La segunda ejecución reprodujo el registro.
Los controles verifican piezas y períodos.
La conclusión para tamaños arbitrarios depende del argumento a mano.
