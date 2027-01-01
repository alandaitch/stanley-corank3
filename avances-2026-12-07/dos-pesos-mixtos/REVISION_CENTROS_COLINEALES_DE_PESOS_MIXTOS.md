# Revisión de Centros colineales de pesos mixtos

29 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## Primera lectura

El presupuesto estricto descarta exactamente el traslado de una parte entre
filas del §3 de Dos cadenas. Si fallasen ambas desigualdades de separación,
el extremo superior y el inferior para $f_U+f_V$ obligarían a agotar las
$2s$ unidades. Los otros cambios del núcleo consisten en elegir posiciones
para los conos o en ordenar filas por subdivisiones y respetan los grupos
de peso fijo.

Al variar los pesos, el factor aportado por el paso $i$ es
$[a_i]_t t^{D-v_i-a_i}$. La suma de esos factores es $[D]_t$ porque
sus intervalos consecutivos particionan los enteros de cero a $D-1$.
El desplazamiento $v_i$ se cancela en los demás términos de la escalera.
Luego puede permutarse el orden de inserción y basta conservar la lista de
tamaños por peso. Los pasos dentro de una cadena trasladan cada corte viejo
en el peso del centro previo. Al pasar a la segunda cadena, la primera ocupa
en sus nuevas capas abscisas menores que $v_i$ y terceros exponentes
menores que $bs$. Esto incluye el caso de núcleo vacío.

Para el criterio de una cadena, si hay largos se gastan primero todos ellos
y hasta $q$ doses. Los doses restantes no superan $q+1$, y un solo largo
ya permite un dos adicional al refinar. Si no hay largos el orden por
número decreciente de doses produce los refinamientos sin redistribución.

## Segunda lectura

La diferencia crítica del vector $h$ no cambia al truncar en cuatro,
porque en un punto pesado aparece una vez la masa total, una contribución
negativa por cada recta incidente y tantas contribuciones positivas como
rectas menos una. Un punto de peso truncado cuatro agota todo el presupuesto
con las rectas incidentes. Para $b\ge4$, si existiera otro ordinario,
su recta con el exterior pesado contendría a lo sumo un centro. Un centro
distinto formaría con ese otro ordinario una recta prohibida. Para
$b=2,3$ y centro pesado, un segundo centro no puede agrupar dos exteriores
por el mismo motivo.

Con pesos menores que cuatro y $b=2$, cada centro triple consume al menos
$s$ y excede estrictamente la cuenta $(2k-3)_+$ en cada parte. Si hay
dos triples solo quedan partes de tamaño uno. Si hay uno, los unitarios
satisfacen el criterio de una cadena. Para $b=3$ la descomposición
$3k-2=k+2(k-1)$ da la reserva de $s$ por doble, y el coste unitario
$3k-3$ cubre $2k$ en largos y tres en los doses. Tras multiplicar los costes
por $2/3$ se conserva la desigualdad estricta requerida. Los casos con
menos de tres centros se ajustan al enunciado citado de Tres colas.

## Controles

El [programa independiente](revision_centros_colineales_de_pesos_mixtos/prueba.py)
se escribió antes de consultar el programa original. Véase el
[registro](revision_centros_colineales_de_pesos_mixtos/prueba.log).
Examina 476 pares de particiones para el criterio de una cadena.
Construye geometrías efectivas con tres o cuatro centros, conservando un
representante por perfil y sin añadir rectas libres largas. Verifica cada
orden de las dos cadenas. El núcleo se obtiene enumerando las ternas
superiores compatibles con las dos proyecciones. Se comparan los numeradores
por inclusión y exclusión de cajas con los de incidencias en 834 casos.
El control auxiliar del autor, que incluye perfiles artificiales y rectas
libres largas, reprodujo su registro sin diferencias.
