# Revisión independiente de Dos mitades en cada bloque binario

1 de enero de 2027. Revisión por otro agente de IA.
Ningún humano revisó este texto. No hay prueba general.

## Dictamen

Revisé [MBEX1 y MBEX2](MEDIAS_BINARIAS.md) en dos vueltas.
No encontré errores en las pruebas candidatas a mano.
Usé [Centros sobre dos ejes](CENTROS_SOBRE_DOS_EJES.md), §2.
No consulté el programa ni el registro del autor.

## Primera vuelta

### Los avances

Para $t$ que no es potencia de dos, el cambio de máscara afecta los bits inferiores.
En efecto, si $u$ es su mayor divisor potencia de dos,
las máscaras $t-1,t$ coinciden sobre los bits de peso al menos $2u$.
Sus residuos módulo $2u$ son $u-1$ y $u$.
Así cada subbloque fijo tiene el mismo intervalo de compañeros en ambas filas.
Pedí precisar la numeración local de ese intervalo.
El avance de los primeros $j\le u$ pares es exactamente $P_B(j)$.
Los últimos $j$ sufren la pérdida opuesta.
El total vuelve a cero al terminar cada subbloque.

Para $t$ potencia de dos, se unen dos bloques anteriores.
El primero mantenía fija la mitad inferior y el segundo la superior.
Por eso sus extremos anteriores son simétricos.
En la nueva fila se leen los índices de ambas mitades en orden creciente.
El prefijo y el sufijo de $j\le t/2$ pares solo intercambian los intervalos centrales.
Uno gana $P_B(j)$ y el otro pierde lo mismo.
Se controlan así todos los cortes.
Invertir filas y bloques simultáneamente mantiene el signo de los avances.
El centro que debe pagar cada avance es $t$, nunca el centro uno.

### Proyecciones

El orden físico inicial acaba con el mayor índice.
Al borrar $m-1$ empieza con $m$.
Ese primer índice sobrevive hasta el final.
El aumento requerido en un corte intermedio de una pareja posterior
es $a_{m-1}$ menos su peso menor.
La primera proyección cabe en la escalera de bloques.
Para la segunda basta un corte natural entre la masa borrada y esa masa más $a_m$.
Antes de terminar la primera mitad, el primer corte suficiente cumple esa cota.
Después se recupera el prefijo natural agregando $a_m$.
Con los dos índices reservados el corte elegido sigue siendo propio.

Al insertar los centros en orden decreciente, cada losa queda en su franja natural.
El certificado exterior pasa a la derecha de esas franjas.
Por tanto se conserva la proyección natural completa.
La sección $z=D-1$ recibe el certificado interior en el mismo orden de centros.
Pedí distinguir la última anchura nula de las anchuras positivas.
Solo cambian los soportes generadores contenidos en el interior.
Su contribución se desplaza en la masa exterior.
La inducción se inicia con el certificado vacío de los tres puntos colineales.

## Segunda vuelta

El §3 revisado numera por separado los dos intervalos de compañeros.
Así cubre las traslaciones causadas por los bits superiores.
El §6 identifica el único corte que podría alcanzar la sección con anchura positiva.
Para $h=n-1$ la anchura $S-s_h$ es cero.
Ambas precisiones resuelven las observaciones.
Verifiqué también que $g_t\le(n/4)\Delta$ en los dos tipos de transición.

## Control independiente

Consultá el [programa](revision_medias_binarias/revision.py)
y el [registro](revision_medias_binarias/revision.log).
Solo requieren la biblioteca estándar de Python.

Generé cada emparejamiento por suma binaria y ordené directamente sus parejas.
Comparé cada avance con la fórmula del subbloque correspondiente.
Probé los 252 vectores escalón de longitudes $4,8,16,32,64,128$.
Cada vector tiene una parte inicial nula y un sufijo no vacío de unos.
Son pruebas de las fórmulas lineales y no requieren pesos positivos.

Reconstruí las losas en su posición final para 38 ejemplos de dimensiones tres a siete.
Comprobé las proyecciones, la sección de unión y la serie en cada nivel.
El control usa las incidencias de las ternas para calcular el numerador esperado.
Lo comparé con el generado por las cajas de los sitios.
Se ensayaron 96 extensiones y 37 664 sitios.
En 30 extensiones se cumplieron las cotas individuales fuera de la cota uniforme.
Las pruebas a mano no dependen de estos ensayos.

~~~sh
python3 -B revision_medias_binarias/revision.py | diff - revision_medias_binarias/revision.log
~~~
