# Revisión de Pulsos de edades en la tira de una recta larga

30 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Revisé [la nota](PULSOS_EN_LA_TIRA.md).
PET1 y PET2 se sostienen como candidatos a mano.

En PET2 la primera columna intervenida desde la derecha tiene
una columna ordinaria al lado porque $j\le K-2$. En el pulso
positivo comprobé también $i=1$, cuando las dos marcas de la
columna coinciden. En el negativo se necesita la marca
adicional en la columna uno. En $i=c-1$ el primer intervalo
está vacío y se empieza por una marca. Las sumas telescópicas
y los requisitos sobre la fila inferior de cada par de bandas
dan la regla de concatenación enunciada.

Para PET1 la cuenta de $E+F$ usa pares exteriores distintos
tanto entre centros como con respecto a las rectas libres.
En el §4 los $K-1$ pasos garantizados al salir de la banda
hacia la ordinaria grande cubren todos los avances horizontales
posibles. La fila de la escalera tiene marcas suficientes
para el primer pulso y no se exige igualdad entre alturas.

En el §5 las primeras bandas capturan exactamente las edades
desde $s$. La contribución de cada recta a edades positivas
menores que $s$ difiere de la diagonal marcada en la suma de
los excesos de pesos exteriores sobre $j+1$. Esto verifica el
signo de (7). El número de pulsos y los altos disponibles dejan
una última banda ordinaria de la reserva. En las bandas de
centros simples las franjas verticales tienen anchos iguales
de una banda a la siguiente. Al subir dentro de una franja
las edades no se acortan y al salir del conjunto protege
la última banda ordinaria. Revisé también $s=1$ y $K=2$.

### Control independiente

Preparé y ejecuté [un programa propio](revision_pulsos_en_la_tira/prueba.py)
antes de leer los controles del autor. Para PET2 usé alturas
de dos a catorce e incluí las dos condiciones superiores
con edades aleatorias en las columnas libres.
Para PET1 tomé casos que satisfacen las hipótesis locales
de cada una de las tres construcciones de los §§4 y 5,
con las reservas completas de esos apartados.
El programa genera las marcas fila por fila, mide las
edades por recurrencia y obtiene el objetivo retirando
puntos de cada recta sucesivamente.

El [registro](revision_pulsos_en_la_tira/prueba.log)
abarca 14 924 casos de PET2 con 2 626 260 celdas y 28 de
PET1 con 4 197 pulsos y 2 916 170 celdas. Se reproduce en
Python 3.10 o posterior con aserciones activas.

~~~sh
python3 -B revision_pulsos_en_la_tira/prueba.py
~~~

## Segunda vuelta

Revisé nuevamente los dos signos, los contactos entre las
bandas y las cotas del §6, incluida la elección de $p$.
Reproduje sin diferencias el registro del autor con 4 218
pulsos iniciales y 160 tableros.

Los controles son auxiliares. No encontré objeciones pendientes.
