# Revisión de Cilindros de inserción

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Conforme con [Cilindros de inserción](CILINDROS_DE_INSERCION.md), §§1–3.
La longitud de una fibra axial no vacía del cilindro es en el truncamiento la longitud inicial más el peso añadido.
Esto sigue valiendo si solo la aporta un origen de borde con longitud inicial cero.
En (3), las series de exceso de multiplicidad son finitas porque en un cruce cada exponente está acotado por $D$.
Cuando un monomio pertenece a varios cilindros, la igualdad de sus excesos en cero y en el límite exige conservar todos esos ejes en cero.
Si pertenece a uno solo no hay condición de cruce.

Para (4), la serie $K_0+J_0$ es la suma de las series de las cajas reunidas en cada eje por separado.
Su constante es el número de ejes con origen interior.
Por ello la diferencia de las constantes dentro del paréntesis es exactamente la cantidad de ejes usados solo desde el borde.
En la inyección descendente la etiqueta sigue presente al tomar divisores, pues sigue presente también un eje de menor índice.
La imposibilidad de una copia compartida de potencia pura en grado $D+1$ usa la cota de las proyecciones de todos los demás ejes.
Con esto, la igualdad de los dos recuentos consecutivos exige que los dos sean nulos.
La igualdad final entre los dos defectos de signos opuestos prueba también la cobertura del ideal antiguo.

Pedí explicitar que se añade una clase paralela completa, para aplicar la fórmula de contracción sin lazos.

## Segunda vuelta

Verifiqué la precisión incorporada en el §1, el ejemplo del umbral y la separación del §3.
En el ejemplo de los dos rayos de masa cuatro, los grados de ausentes mínimos de la proyección son $5,4,4,6,7$.
Las cancelaciones con tres esquinas de la escalera dejan dos términos negativos de grado cuatro.
La condición de contacto en la primera coordenada descarta todos los puntos interiores propuestos, también tras dilatar.
Reproduje el registro del autor y comprobé el alcance del §4.
Sin observaciones pendientes.

## Control propio

Preparé y ejecuté [Cajas](revision_cilindros_de_insercion/cajas.py) antes de ver el programa del autor.
Véase el [registro](revision_cilindros_de_insercion/cajas.log).
Tomé todos los conjuntos no vacíos de parejas con suma $n=c+D-1$, sin prescribir su cardinal.
Para cada uno tomé todos los conjuntos no vacíos de sitios que contienen sus orígenes interiores.
Cuando hay más de dos sitios interiores disponibles exigí que se usara al menos un origen interior.
Los parámetros $(c,D)$ son $(2,1)$ hasta $(2,4)$, $(3,1)$, $(3,2)$ y $(4,1)$.

El programa dedujo la única lista posible de coeficientes de $R$ hasta $D$ por diferencias del número de monomios en la unión de cilindros.
No exigí realizabilidad matroidal de esos coeficientes.
Comparé la cobertura y la prueba de cruces con el conteo directo en $D+2$ para esa lista.
Si pasan los cruces, estos se agotan en grado a lo sumo $D-1$ y la lista ya da la serie completa por (2).
Las tres últimas columnas cuentan los datos ensayados, los éxitos y las discrepancias al bajar a $D+1$.
Comprobé que cada discrepancia tiene algún eje usado solo desde el borde.
En los éxitos probé también los pesos de uno a $D$ y el peso $3n$.

Para el §3 conté 28 divisores, ocho mínimos posibles de triángulo y 27 puntos disponibles.
No encontré contactos válidos entre dos de esos triángulos que cubrieran los tres lados.
Comprobé el numerador inicial y las series después de insertar cada peso de uno a cuarenta.
Los controles son ilustrativos.
