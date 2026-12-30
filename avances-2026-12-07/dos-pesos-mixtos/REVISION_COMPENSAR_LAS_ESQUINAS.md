# Revisión de Compensar las esquinas con rectángulos y cuadrados

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

Dos lecturas de [Compensar las esquinas](COMPENSAR_LAS_ESQUINAS.md)
por una instancia distinta de la autora. No hay prueba general.
Ningún humano revisó este texto.

## 1. Primera lectura

Revisé los casos de [Esquinas](ESQUINAS_PARA_MASAS_PARES.md), EP,
§§3–6, y las capacidades de [Tiras de cuatro filas](TIRAS_DE_CUATRO_FILAS.md),
TC, §§3–4, que se modifican en la prueba.

Al corregir un tres, el lado izquierdo y el derecho de (2) dan
coeficientes $7,8,3,2,1$. Dentro de las tiras quedan cuatro dominós y
una suelta. Tras quitar las partes ordinarias cortas y los fragmentos,
las capacidades de las dos tiras son múltiplos de tres no negativos.
Se mantiene ese hecho con cualquier cantidad de treses añadidos al
comienzo de la horizontal. En el caso enteramente horizontal se desplaza
el comienzo a la clase uno solo si las marcas anteriores están en la
clase cero.

Los contactos se comprueban tras abrir los cortes de la disposición
residual que recibirán las tiras. En particular el último rectángulo de
altura cuatro de la pareja izquierda necesita dos edades en el borde
nuevo. La base de ese rectángulo no puede encontrarse en la fila
$Y-4$, por $4f_j\le b_{j+2}-3\le Y-3$. En el contacto con una tira
horizontal anterior, cuya última columna tiene edad inferior a tres,
la edad uno del fragmento en la fila tres basta. Si se usan dos o más
compensaciones con $Y\equiv2\bmod3$, la marca en la fila uno queda
fuera de todos los comienzos de treses posteriores. En los demás
casos de repetición la primera columna de la vertical anterior no
presenta marcas.

## 2. Segunda lectura

Revisé los intercambios y la cuenta de reservas después de probar los
contactos. Los cambios de tres unos por un tres nunca necesitan abrir
una tira ya compensada. Con $Y=2$ la excepción de residuos $(1,2)$
usa la compensación directamente. En la aplicación de EP con una
sola excepción y $Y\ge8$ sigue habiendo lugar para las opciones de esa
nota. Cuando se necesitan varias compensaciones las excepciones
posteriores a la primera ya cuentan con protección en ambas tiras.

Para la compensación aislada con $Y<8$, el orden de masas pequeñas
da $X_j\ge67$. Los seis comienzos residuales elegidos tras los $P$
primeros se encuentran antes de $3P+X_j$ aun si el primer comienzo
es uno. No se requieren sus reservas. En el caso de $b\ge2$ excepciones
se dispone de $28(b-1)\ge6b$ treses sin esa función. El cambio en
$\alpha,M$ conserva el área y las dos desigualdades de TC. El margen
de cuadrados cubre las opciones I que queden. La primera columna
de la disposición completa permite las inserciones de rayos solo de
triples. No quedaron objeciones a la prueba candidata.

## 3. Control independiente

Escribí el [programa](revision_compensar_las_esquinas/prueba.py)
antes de leer el control de la nota. Recalcula las edades por la
regla de las dos sucesoras en cada celda y la diferencia de
histogramas de las compensaciones. Usa masas horizontales 88 y 92
con diez masas verticales de dos a 28, y una prueba horizontal de
masa 90. Ensaya cuatro inserciones consecutivas, con o sin una
inserción ordinaria previa, y un corte posterior a la derecha.
Los casos horizontales omiten los dos pasos opcionales.

Son 162 pruebas locales con 2 140 272 celdas comprobadas. Se usan
entornos artificiales con las protecciones exigidas, sin suponer
que provengan de geometrías. Reproduje aparte el registro de la
autora. El [registro independiente](revision_compensar_las_esquinas/prueba.log)
se reproduce desde su carpeta con Python 3.12 y aserciones activas.

~~~sh
python3 -B prueba.py | diff - prueba.log
~~~
