# Revisión de Incidencias con dobles

30 de diciembre de 2026. Revisión independiente por otro agente de Codex (OpenAI).

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera vuelta

Revisé [Incidencias con dobles](INCIDENCIAS_CON_DOBLES.md), teorema ICD1.
No encontré objeciones matemáticas.
Acepté las referencias CT, IS, PE y PA con los alcances allí declarados.

**Diferencias.**
El mayor rayo separa las incidencias de dobles en dos grupos.
El primero suma a lo sumo $em$ por las parejas exteriores al rayo.
El segundo suma a lo sumo $em$ por contener a lo sumo $e$ puntos.
Esto asegura $e\to\infty$.
Cada incidencia cuenta en una transversal de tamaño acotado.
Las cuentas de edades cero a dos crecen más que linealmente.
El corte $d$ existe por extracción en dimensión fija.

Si $D_j(q)=O(m)$ para $2\le j<d$, solo hay $O(m)$ parejas mixtas entre rayos.
En efecto, el primer rectángulo al comenzar con el punto ligero tiene diferencia positiva.
Lo mismo ocurre para una transversal con punto ligero que aporta en edad $j$.
Las incidencias de dobles fuerzan más que linealmente muchas parejas ligeras entre rayos.
La cuenta $q_j$ fuerza lo mismo entre pesados.
Al promediar sobre la clase mayor, la menor queda concentrada en un rayo.
Solo puede tener $O(1)$ excepciones.
Esto contradice la cota inferior entre rayos.

Para $j\ge d$, cada incidencia de peso al menos $j+2$ consume una unidad de $q_j$.
Con varias incidencias en una transversal, la truncación deja al menos esa cantidad.
Los puntos correspondientes suman $o(m)$.
Fuera del posible rayo mayoritario quedan $O(1)$ de esos puntos.
Así los pares negativos de (1) suman $o(m)$.
Con $q_j=o(m)$, desaparecen desde cierto término.
La desigualdad (2) resulta de separar los rectángulos que terminan en $j$.

**Islas.**
La proyección de $E_B$ en las coordenadas $A$ a $B$ es sobreyectiva.
La proyección de $[2][B]$ vale dos hasta el penúltimo índice y termina en uno.
Por eso puede restarse un múltiplo pequeño, incluso con igualdades antes del último paso.
En dimensión uno solo hace falta positividad.
Los ciclos completan cualquier resto no negativo y no creciente.
La reserva de opciones admite ambos signos.
En la primera coordenada proyectada, las diferencias generan $-e_A$.
Las restantes se obtienen sucesivamente.
El símplex finito fija las áreas y los lados antes de redondear.
La corrección necesita una cantidad acotada de intercambios.

Verifiqué el margen de los triángulos.
Cada sitio exterior cuya reparación invadiría el triángulo ya alcanza una marca en tres pasos.
Con longitud impar, la última lateral cubre el extremo sin marca de la hipotenusa.
La reparación deja intactas las edades interiores.

**Escalas.**
Si $q_3$ queda acotado, todos los puntos de trabajo terminan siendo dobles.
Tras dividir, el tablero tiene ancho y alto $O(m)$.
Los bloques no buenos son los rayos y suman $m-1$ incidencias.
La suma sobre transversales coincide con el histograma buscado.
El déficit de edad uno después de dividir es $F_2$.
Por tanto se cumplen las condiciones de IS desde su fórmula (3).
La dilatación devuelve el histograma pedido.

En los demás casos, (1) controla las escalas pequeñas y las de orden lineal.
La fórmula (2) asegura la caída estricta final dentro de cada grupo no unitario.
Cada grupo de edades mayores cuesta $o(t)$ en la escala siguiente $t$.
Las islas acotadas se insertan en cantidad $O(m)$.
Para $d\ge4$ quedan las diferencias necesarias después de descartar $O(m)$ rectángulos.
La cadena de aplicaciones de PA amplía el intervalo interior estrictamente en cada paso.
La menor multiplicidad entre los tipos reservados sigue siendo superlineal.
El fondo tiene las cuentas correctas desde $d$ y permite aplicar PDC1.

**Edad dos y agrupamiento.**
El cuadrado de nueve por nueve admite cuadrados de tres por tres.
Los cambios de seis y ocho conservan el déficit y la cota dos.
Sus variaciones de marcas son opuestas y unitarias.

Con $d=3$, cada rayo impar usa incidencias que aportan a $q_3$.
La cota indicada permite elegir $L$ con $L^2o=o(q_3)$.
Los recortes dejan ambas dimensiones al menos $L-5$.
En el grupo mixto, cada tira angosta necesita a lo sumo dos bloques no cuadrados.
Los grupos internos gastan $o(q_3)$ celdas de edad tres.
La región regular cubre $H-o(H)$ celdas.
Con márgenes fijos admite una cantidad proporcional a $H$ de cuadrados separados.
Las islas consumen $O(m)$ cuadrados.
La última corrección consume $o(H)$ y no altera la cola.

## 2. Comprobaciones independientes

Escribí y ejecuté el [programa](revision_incidencias_con_dobles/prueba.py) sin consultar el programa ni el registro del autor.
El [registro](revision_incidencias_con_dobles/prueba.log) cubre estos casos.

- Enumeré las 1551 listas no decrecientes de masa hasta 24.
  Exigí al menos dos entradas y pesos desde dos.
  Verifiqué las identidades por transversal y las diferencias por rectángulo.
- Construí islas triangulares para longitudes de cuatro a 41.
  Verifiqué compatibilidad, edades y margen inalterado.
- Construí pares de islas diagonales para índices de tres a diez.
  Verifiqué los cambios de PA y la generación por diferencias.
- Verifiqué los ocho dibujos y el aumento de marcas por coordenadas.
  Comprobé 961 rectángulos con ambos lados de cinco a 35.
  Ensayé ambos cambios unitarios también dentro de un fondo regular.

Ejecutá desde esta carpeta con Python 3.10 o posterior y aserciones activas.

~~~sh
python3 -B revision_incidencias_con_dobles/prueba.py
~~~

El control no determina la constante de ICD1.

## 3. Segunda vuelta

El autor corrigió un artículo repetido en la construcción triangular del §3.
Revisé la aplicación de IS, las proyecciones y la región regular final.
Reproduje el [registro del autor](incidencias_con_dobles.log) después de completar el programa independiente.
No encontré objeciones nuevas.
