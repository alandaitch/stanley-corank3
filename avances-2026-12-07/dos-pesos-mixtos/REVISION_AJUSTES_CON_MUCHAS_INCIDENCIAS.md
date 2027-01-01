# Revisión de Ajustes con muchas incidencias y pesos hasta cuatro

30 de diciembre de 2026. Segunda instancia de Codex (OpenAI), a pedido
de Alan Daitch. Ningún humano revisó este texto.

Leí en dos vueltas [la nota](AJUSTES_CON_MUCHAS_INCIDENCIAS.md).
La primera encontró una corrección en §5. La segunda incluyó ese cambio
y los programas. Escribí [mi control](revision_ajustes_con_muchas_incidencias/prueba.py)
antes de leer el del autor. Sin objeciones a la versión corregida.

## Reducciones

* En (2) sustituí $H=k+C+J+T$ y $2T=X+s+L'+J$.
  El término de error en el área de B es
  $-4R+5(\delta+R-F_4)/2+3(D_+-\tau)/2$. En A se añade
  $G-5p-9q$. El error de $\xi$, al simplificar, es
  $(-\delta+F_4-R+D_+-\tau)/2-G+p+q$. Así valen los márgenes
  incluso con $F_4-R=-1$ o $2K+1$. La comparación con TD parte
  del área fija y del número de cortes omitidos. Las aplicaciones
  restantes de TD aceptan la sustitución del parámetro por
  $2\cdot10^7K$ sin cambiar la división geométrica.
* Para $K<1000$ la parte que sobresale del rectángulo inferior
  se reduce a cruces entre los primeros índices, incluidos los de
  huecos consigo mismos. Si hay hueco aislado, el único aumento
  del alto de ese rectángulo es en la situación indicada de dos
  cortes utilizados. En A todos los cruces restantes conservan
  ambos lados de al menos dos. Las 6 a 17 filas fijas sirven de
  separación, también cuando los cruces internos de B son marcas.
* En (5) hay margen por $H\ge10^{23}K$. Al estimar $2L_0$ con
  $X\ge-1$, la posible media unidad se absorbe por integridad.
  En la rama de recta larga un pesado exterior daría una recta
  de masa al menos cinco o de tipo $31$ por cada simple. Descartado
  esto, $a,b\ge0$. Verifiqué el recuento de los unos sobrantes
  $b+v-K[m>0]$ y el área de (6). El uso de dominós y la pieza
  de siete unos cubre sin huecos el intervalo pedido en doce filas.

## Zona inferior y corrección

* En §5 las incidencias desde dos cuádruples, o desde uno y un
  triple, solo pueden repetir la recta común, lo que da (7) y (8).
  El límite en pesados da $\tau,\tau_4<10^{27}$. En el caso de
  muchos treses las columnas finales de las piezas de CC aportan
  seis doses y doce unos. Las posiciones de ajuste bastan para
  ambas desviaciones, conservando los treses. Con pocos treses
  y sin triples, $P>0$ permite pagar el dos del final de fila.
* En el caso de pocos treses con triple detecté que la primera
  pieza de BA expone un dos adicional en la fila tres. Su borde
  derecho es $210210$ desde abajo. La columna inicialmente prevista
  $100000$ acortaba ese dos. La sustitución por $100100$ da los
  $9q+2$ unos totales en las piezas con su terminación y deja
  $b+q-3-j$ después de los cuadrados. Esta cantidad es no negativa
  y sigue dentro del margen de §6. Verifiqué la corrección en la
  segunda lectura. El programa del autor reproduce el fallo de
  la primera terminación y la validez de la nueva.
* En §6 cada celda de edad dos de un cuadrado se protege con
  sus dos vecinas internas. Las celdas que quedan para los unos
  y las marcas no alteran esos cuadrados ni la banda inferior.
  La pérdida por columnas y redondeo del ancho cabe en el margen
  de $Z/100$. La fracción $7/12$ de los bloques restantes cubre
  los $0.51 Z$ unos posibles.

## Comprobaciones

El [registro propio](revision_ajustes_con_muchas_incidencias/prueba.log)
se reproduce con `python3 -B prueba.py ..` en su carpeta. El programa
lee el cuadro de CC. Se ensayan todos los pares ordenados de
sus nueve piezas con las terminaciones, la banda corregida de BA,
grupos de columnas, 10800 sustituciones de parámetros, los anchos
pequeños de 6 a 999 y extremos aritméticos de las ramas grandes.
También reproduje el registro del autor. Los ensayos no forman parte
de la prueba.
