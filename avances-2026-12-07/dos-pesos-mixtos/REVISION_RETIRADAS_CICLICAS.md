# Revisión de Retiradas cíclicas y balance de tres paredes

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera lectura

Revisé [Retiradas cíclicas](RETIRADAS_CICLICAS.md) sin consultar el programa original.

El cierre se reduce a las inclusiones al cruzar los tres umbrales.
Para la pureza, un maximal inferior de pared tiene que entrar al núcleo.
Basta verificar su proyección porque al bajar en el eje omitido se llega a cero.
Un extremo inferior de arista debe poder entrar en una pared.
Pedí aclarar el uso de la intersección con el eje para medir la proyección de una pared.
Si la masa de arista es cero, el extremo ya tiene el grado permitido.

La contribución de cada columna de altura $H$ es $t^l[H]$.
La suma y la factorización por los intervalos de los centros dan la igualdad del §3.
Las retiradas conservan las listas ampliadas en el sentido polinómico.
Al recuperar las partes por diferencias, cada retirada consume una unidad de multiplicidad en su origen y da otra en su destino positivo, si lo hay.
El orden decreciente respeta todas las dependencias porque las flechas bajan estrictamente.

En el §5 basta la identidad de Bézout entera para los intervalos de longitudes dadas.
El paso de Euclides escrito da esa identidad.
El segundo parámetro elimina la tercera coordenada y queda una sola relación entre dos intervalos coprimos después de dividir por el divisor común.
La separación por más de la masa exterior impide que se mezclen las potencias consideradas.

## 2. Comprobación del ejemplo en sentido inverso

[Programa propio](revision_retiradas_ciclicas/control.py) y [registro](revision_retiradas_ciclicas/control.log).
Se recorrieron las ocho orientaciones.
Para cada pared se eligieron directamente todas sus masas de salida en $0,\ldots,9$.
Se restaron los intervalos correspondientes del perfil ampliado.
Las diferencias consecutivas del resto dieron las multiplicidades de partes finales.
Solo se conservaron las que admitían una lista de partes positivas y cabían para alguna permutación del núcleo.
Este orden de cálculo no enumera extracciones.

Al reunir las paredes exigí una misma permutación y la condición de extremos del §2.
Solo hubo dos resultados, ambos de la orientación $010$.
En ambos se reconstruyó el ideal completo desde los umbrales.
El conjunto de divisores de su capa superior coincidió con ese ideal.
Se comprobó la serie del núcleo y de la geometría contando los subconjuntos generadores de cada tamaño con coeficientes binomiales.
El perfil completo fue
$$
             (1,3,6,10,15,21,27,33,38,41,40,33,21,9).
$$
La exclusión de las otras orientaciones es asistida por cómputo y corresponde al núcleo fijado en el §6.

## 3. Segunda vuelta

Verifiqué la aclaración sobre la proyección de las paredes y el texto final.
El control original usa retiradas sucesivas y el mío usa la igualdad de perfiles por pared.
Ambos dan los mismos éxitos finales.
Reproduje los dos registros.
Sin objeciones pendientes.
