# Revisión de Abrir un rayo puede impedir la inserción desde un certificado fijado

1 de enero de 2027. Codex (OpenAI), a pedido de Alan Daitch.
Revisión independiente de [AURAX1](ABRIR_UN_RAYO.md).
Ningún humano revisó este texto. No hay prueba general.

## Primera lectura

Los seis cortes interiores dan quince sitios de anchuras de suma 21.
Las coloraciones por tramos son compatibles.
Un ciclo en los cambios cruzaría alguna separación entre colores
en ambos sentidos, imposible entre dos listas no decrecientes.
Se aplica [FTUPX2](FIBRAS_DE_TIPOS.md).
Las parejas indicadas disjuntas dan extensiones simples de rango tres.
Sus masas son 8, 6 y 4, quedando 3 para el punto de índice cero.
Al abrir la pareja de masa 6 quedan dos pesos 3.
El orden alternativo corresponde a la palabra de pesos $(4,4,2,2,3,3,3)$.

La dilatación de [Inserción simbólica](INSERCION_SIMBOLICA.md), §1,
se aplica a las anchuras y a las masas de rayos.
En ambos órdenes se dilatan simultáneamente por el mismo entero positivo.
Por tanto se conserva la existencia y también la inexistencia
sin restringir el peso nuevo.
La obstrucción afecta a un certificado de la eliminación fijado de antemano.

## Control independiente por satisfacibilidad

Preparé y ejecuté [el programa](revision_abrir_un_rayo/revision.py)
antes de consultar el código y el registro del autor.
Usé Python 3.12 y Z3 5.4.1 con variables booleanas y restricciones de cardinalidad.
La búsqueda no recorre franjas.

Hay 45 elecciones interiores posibles y 60 de borde.
Una variable indica si se usa cada pareja de origen y dirección.
Cada sitio interior debe usarse en al menos una dirección.
Sea $G$ el ideal anterior.
Para un eje $i$ y una base $b$ de rayo, sea $h$ la longitud del rayo en $G$.
Llamo punta al primer ausente, de coordenada axial $h$.
Otra variable marca el rayo si está en la proyección de algún origen elegido en $i$.
Exijo lo siguiente.

* Si se marca el rayo, alguna pareja elegida que lo cubre
  debe tener anchura axial inicial $h$.
* Dos rayos marcados nunca pueden tener la misma punta.
* En cada grado $\ell$ se marca una cantidad de rayos con punta en ese grado
  igual al coeficiente de $R-(1-t)H_G$.
  Para ello se usa $[t^\ell]R=\ell+1-\sum_j\max(0,\ell+1-21+g_j)$
  desde cero hasta 19. No hay puntas posibles de grado superior.

Justifico la equivalencia con el modelo de
[Cilindros de inserción](CILINDROS_DE_INSERCION.md), §2.
Si existe la traslación, todos los sitios están cubiertos
y los cruces de cilindros están dentro de ambos ideales de eje.
En un rayo marcado con $h>0$ el último punto de $G$ está
en algún ideal de eje.
Si es de otro eje, la condición de cruces obliga a que también
esté en el ideal de su propia dirección.
Por tanto el segmento inicial cubierto en esa dirección tiene longitud $h$.
Si $h=0$, toda pareja elegida que cubre el rayo tiene anchura axial cero.
No hay puntas repetidas porque están fuera de $G$.
En peso uno se añade exactamente una por rayo marcado,
lo que da la condición de grados.

Recíprocamente, cada rayo marcado aporta al aumentar el peso
un segmento nuevo que empieza en su punta.
Dos cilindros marcados de ejes distintos no se cruzan fuera de $G$.
Un punto mínimo de tal cruce exterior sería el primer ausente
sobre ambos rayos, en contra de la unicidad de las puntas.
Los segmentos de peso $f$ son por tanto disjuntos
y la serie total es
$$
       H_G+[f]\bigl(R-(1-t)H_G\bigr)=t^f H_G+[f]R .
$$
Esto justifica tanto el ensayo positivo como el negativo.

## Segunda lectura y recuento

El [registro](revision_abrir_un_rayo/revision.log)
da una elección en el caso inicial y confirma la imposibilidad al abrir.
Comprobé las series por enumeración de monomios para pesos 1, 2 y 21
en la elección encontrada.

Después añadí [el recuento completo](revision_abrir_un_rayo/contar.py)
con el tercer caso.
Tras cada solución se excluye su asignación de las 105 variables de parejas
mediante una cláusula.
El programa termina cada caso solo cuando Z3 declara insatisfacibilidad.
Se conservan por separado las ternas de bases distintas que se obtienen.
El [registro adicional](revision_abrir_un_rayo/contar.log) da estos recuentos.

| Orden | Masas | Elecciones | Ternas |
|---|---|---:|---:|
| Inicial | 8, 6, 4, 3 | 3 | 3 |
| Inicial | 8, 4, 3, 3, 3 | 0 | 0 |
| Modificado | 8, 4, 3, 3, 3 | 35 | 35 |

En la versión final se precisó que no se exige pureza de las proyecciones
sobre los dos ejes restantes.
El programa del autor usa [FRCIX1](FRANJAS_DE_CILINDROS.md)
y [PUNOX1](PESO_UNO.md).
Comprobé el uso de las alturas del ideal anterior, la lista de masas,
la recuperación del peso uno y los ensayos de coeficientes.
Los tres recuentos de ternas de su registro coinciden con los anteriores.
Los números de estados visitados corresponden a su recorrido por franjas.

Revisión favorable de la proposición asistida por cómputo.
