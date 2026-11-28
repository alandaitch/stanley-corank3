# Once pilas cubren el cono que refuta la conjetura B

Tomemos el plano $PG(2,3)$ con sus 13 clases.
Normalizamos cada punto proyectivo haciendo uno su primera coordenada no nula.
Numeramos los puntos ordenando lexicográficamente esas ternas, desde cero.
Fijemos el siguiente orden, de mayor a menor peso.
$$12,2,0,8,11,1,6,10,7,9,5,4,3.$$

**Resultado.** Ninguna pila cumple simultáneamente la dominancia requerida por la conjetura B.
Sin embargo, once pilas explícitas cubren todos los pesos decrecientes de este orden.
Los empates también están permitidos.
El segundo resultado afirma la existencia de un ideal puro en todo ese cono.

**Búsqueda de dominancia.** Representamos cada conjunto mediante sus 13 indicadores en el orden anterior.
Sea $c_j(D)$ la cantidad de elementos de $D$ entre las primeras $j+1$ clases.
Sean $U$ un corte inferior, $V$ un corte superior y $p$ el centro superior.
La dominancia simultánea de ambos lados equivale exactamente a
$$0\le c_j(U)-c_j(V)\le\mathbf1_{p\text{ está entre las primeras }j+1}.$$
Esto sigue tomando también los complementos en los puntos activos.
Es la definición del repositorio, RESULTADO.md, sección cinco.

El control rev_conjetura_b.py genera las rectas como núcleos de formas lineales ternarias.
Un estado registra los puntos restantes y la tupla de cortes en la fila anterior.
Para cada nuevo centro ordena sus grupos de todas las maneras.
Conserva una fila cuando cada corte encuentra algún corte anterior bajo la desigualdad precedente.
Estos datos determinan todos los pasos futuros.
Si los puntos restantes fueran colineales, habría concluido una pila.
Hay 312 estados iniciales, 54 en el segundo estrato y 14 en el tercero.
Ninguna fila sobrevive hasta el cuarto estrato.
La lista completa por centro aparece en rev_conjetura_b.log.
Esto refuta B con un espacio lineal genuino.

**Certificado positivo.** Numeremos ahora las clases por su rango en el orden de pesos.
En cono_compacto.json cada fila contiene un centro y la lista de máscaras de sus cortes.
La validez numérica sólo requiere encontrar $U$ para cada $V$ con
$$a(V)\le a(U)\le a(V)+a_p.$$
La fila inferior se comprueba contra la superior inmediatamente siguiente.
El programa cert_cono_orden.py verifica cada máscara contra las incidencias verdaderas.
También comprueba que los puntos finales son colineales.

Escribamos $d_j=a_j-a_{j+1}$, con $a_{13}=0$ e índices desde cero.
Entonces $a(U)-a(V)=\sum_j(c_j(U)-c_j(V))d_j$.
Cada comparación numérica expresa la no negatividad de una forma lineal entera en $d$.
Primero supongamos todos los $d_j$ estrictamente positivos.
Una comparación con coeficientes no negativos es automática.
Una con coeficientes no positivos y alguno negativo resulta imposible.

Para que una pila falle debe fallar algún corte de alguna fila.
Para ese corte, cada opción inferior debe violar al menos una comparación.
El control enumera exhaustivamente esa disyunción para las once pilas.
Luego exige que fallen todas simultáneamente.
Después de quitar duplicados quedan 384 hojas.
Cada hoja exige que una lista de formas lineales sea estrictamente negativa.
En cono_farkas.json se indican formas concretas de esa lista, con repeticiones permitidas.
Su suma tiene todos los coeficientes no negativos.
Como $d_j>0$, la suma no puede ser estrictamente negativa.
Esta contradicción descarta cada hoja mediante aritmética entera.
Se necesitan hasta 53 sumandos por hoja.
Por tanto uno de los once certificados funciona en cada vector estrictamente descendente.

La validez de una pila es una intersección finita de uniones de desigualdades cerradas.
La unión de las once regiones también es cerrada.
Por densidad, cubre todo el cono decreciente, incluso sus empates.
La identidad de pegado demuestra pureza y el polinomio requerido en cada región.

**Controles.** cono_compacto.py buscó las pilas minimizando cortes sin protección por dominancia.
cert_cono_orden.py relee las pruebas usando sólo enteros y la biblioteca estándar.
El modo opcional de construcción obtuvo multiplicadores por optimización lineal.
La verificación posterior no depende del optimizador.
La revisión independiente rev_cono_pg13.py reconstruyó las incidencias y verificó los 264 cortes.
También comprobó directamente el cubrimiento del simplex cerrado con aritmética lineal SMT.

El argumento no cubre automáticamente otros órdenes de pesos sobre el mismo plano.
No refuta la conjetura A ni la conjetura de Stanley.
