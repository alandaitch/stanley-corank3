# Revisión de Del tipo universal a una pila tropical tipada en cualquier orden

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Revisión independiente de [OTROX1–3](ORDEN_TROPICAL.md).
Ningún humano revisó este texto. No hay prueba general.

## Primera lectura

Usé las reglas de [Pilas tropicales](../../avances-2026-11-29/general/RESULTADO.md), §3.1.
La primera versión que revisé ya incluía la elección por demandas
y restringía el argumento al corrango tres.
Por separado llegué a la misma elección de la firma.

La restricción conserva la universalidad y la compatibilidad
por [TUPX1](TIPOS_POR_RESTRICCION.md).
Una coincidencia de sitios ponderados haría que los cambios de color
fueran una circulación en un grafo acíclico.
Así cada sitio determina una coloración sobre el soporte presente.

Si $u$ exige el color $i$ en $v$,
toda flecha antigua se prolonga hasta $i$ porque es el único sumidero posible
entre los vértices que reciben flechas.
Una nueva flecha $i\to j$ hace que $j$ quede aislado en las antiguas.
La única dirección antigua de cambio es entonces $k\to i$.
En una repetición, $i\to j$ ya sería una dirección antigua, imposible.
En la primera llegada se cumple la incomparabilidad requerida en TUPX1
para unir las dos clases de $i$.
Las inclusiones de esa regla se saturan porque cubren todo el soporte.
Así el color pedido está disponible.

Para dos exigencias distintas hacia el mismo sitio,
el origen de una y el de la otra tienen saldos de signos opuestos
en los dos colores pedidos al compararlos.
Con tres colores existe un camino del negativo al positivo.
Las extensiones que dan las demandas añadirían la flecha inversa.
Esto prueba la unicidad del color pedido.
No se está afirmando esa conclusión para más colores.

La monotonía resulta directamente de las demandas desde sitios distintos.
Al verificar la regla de la recta para un sitio adicional,
la antigua restricción puede haber perdido un color.
Las flechas se comparan todavía en las dos extensiones completas.
Los signos estrictos dan la misma contradicción si la letra entrante
no lleva el color demandado.
Si lo lleva, su restricción es positiva
y el sitio habría sido elegido.
La elección conserva cada color guardado para repeticiones.
El descarte de duplicados respeta esas decisiones
porque la coloración presente queda determinada por el sitio.

En OTROX2 se aplica [W82](../../WEIGHTED_RESULTS.md) con la convención de máximo.
La región definida por sectores abiertos es convexa
y queda acotada en el plano tropical si aparecen los tres colores.
De faltar uno, bajar indefinidamente su coordenada conserva los sectores.
Una región del prefijo tiene un punto fuera de las restantes rectas
porque estas forman una unión finita de conjuntos de interior vacío y cerrados.
Se obtiene la correspondencia requerida para 5.1 bis.

## Segunda lectura

En OTROX3 la igualdad de volumen de [VYLSX2](VOLUMEN_Y_LISTAS.md)
y el orden único dan la compatibilidad sin exigir intercambio.
La parte citada de [ICOLX4](INDEPENDENCIA_DE_COLORACIONES.md)
usa solo la multiafinidad del volumen en los pesos.
Para realizar la extensión pedida en §3,
las transversales con la letra entrante proceden de la primera extensión
y las demás de la segunda.
El carácter inducido del complejo de VYLSX1 basta para obtener la celda completa.
Como ocupa todo el prefijo procede de una coloración restringida.

La aplicación a Fano usa las dos igualdades de VYLSX3
y la anulación del defecto sin el punto 5.
En una palabra sin repeticiones se puede llevar el último punto al 5
por simetría y, al llegar, se cumplen ambas igualdades.
En el ejemplo del uniforme de cinco puntos comprobé la falla
al elegir sin atender las demandas.
En efecto el sitio $(1,2,1)$ exige cero en $(2,1,1)$
y la extensión $00122$ daría dos en este último.

## Control propio

Preparé y ejecuté el [control](revision_orden_tropical/revision.py)
antes de consultar el programa del autor.
Usé prefijos con multiplicidades de cero a dos.
Se empieza en cada base y se recorren por masa creciente los estados alcanzables.
Se comprueban los numeradores por soportes en cada estado.
Para cada paso se enumeran todas las extensiones simultáneas posibles
y se verifican las reglas para todas las que obedecen las demandas.
En Fano se exige en cada prefijo con el 5 presente
alguna de las dos igualdades de OTROX3.
Se permite pasar de una igualdad a la otra.

| Caso | Estados | Pasos | Firmas por la regla | Elecciones arbitrarias que fallan |
|---|---:|---:|---:|---:|
| Uniforme de cinco por intervalos | 192 | 600 | 760 | 32 |
| Uniforme de seis por intervalos | 656 | 2544 | 3520 | 576 |
| Fano por VYLSX3 | 1400 | 5344 | 7392 | 240 |

El [registro](revision_orden_tropical/revision.log) incluye 720 incorporaciones
del punto 5 en Fano, contando las repeticiones.
También ejecuté el programa del autor y reproduje su registro.
Su exploración de Fano comprueba las reglas locales en más estados,
incluso cuando la serie no es la del plano.

Revisión favorable en el alcance de las tres afirmaciones.
Los controles no intervienen en las demostraciones.
