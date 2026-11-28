# Fondo genérico de peso común con hasta tres multiplicidades excepcionales

Fijemos un entero $b\ge1$ y una simplificación antigua de rango tres.
Elijamos hasta tres clases antiguas independientes con pesos arbitrarios.
Las demás clases tienen pesos $b a_p$, donde los $a_p$ son enteros positivos.
Agreguemos $r$ puntos genéricos de peso $b$.
Cada pareja que involucra un punto nuevo determina una recta ordinaria.

**Teorema.** Para $r$ suficientemente grande, el dual admite un ideal de orden puro.
El umbral depende solamente del núcleo normalizado y de sus incidencias con las excepciones.
En particular, no depende de $b$ ni de las multiplicidades excepcionales.
Para una o dos excepciones, la independencia es automática.

**Reducción.** Retiremos las excepciones y dividamos por $b$ todos los pesos restantes.
Llamemos $Q$ al núcleo normalizado incluyendo los nuevos puntos, ahora unitarios.
Si sus antiguos puntos no generan rango tres, declaremos antiguos tres puntos genéricos.
Con ello podemos suponer que la restricción antigua de $Q$ tiene rango tres.
Las tres declaraciones sólo aumentan el umbral por una constante.
Sea $W$ la masa de $Q$. El grado superior buscado para $Q$ vale $W-3$.

Numeremos los puntos excepcionales mediante índices de $\{1,2,3\}$.
Para cada $i$ necesitamos la escalera $E_i$ de su contracción, sobre las otras coordenadas.
Sus partes corresponden a los grupos de puntos de $Q$ colineales con $i$.
Cada uno de los $r$ genéricos aporta una parte unitaria.
Estos grupos y rectas se consideran antes de insertar las excepciones.

En la composición de $E_i$ ponemos sus partes según aumente la coordenada $j$.
Aquí $j<k$ son los índices restantes.
Una parte de masa $g$ comienza en el corte acumulado $c$.
La escalera se encuentra en el complemento del cuadrante superior generado por
$$
  v_i=0,\qquad v_j=c,\qquad v_k=W-c-g.
$$
En efecto, los cortes internos anteriores valen hasta $c$.
Los posteriores valen al menos $c+g$.
Esos cuadrantes son precisamente los mínimos del complemento, incluyendo los dos extremos.
Si $g\le2$, el grado de esa condición supera $W-3$.
Por tanto, sólo hay que imponerla cuando $g\ge3$.

Si existe la excepción $j$ y la recta $ij$ tiene puntos del núcleo, ponemos primero ese grupo.
Igualmente, una recta especial $ik$ con grupo no vacío va última.
La independencia garantiza que esos dos grupos son distintos.
En los demás lugares elegimos un orden arbitrario de los grupos antiguos.
Intercalamos los genéricos para separar todos los grupos interiores y ambos extremos.
Por ejemplo, repartimos sus $r$ partes unitarias equitativamente entre los intervalos intermedios y terminales.
Cada grupo interior queda a distancia $\Omega(r)$ de los extremos y de los demás grupos interiores.
Los grupos de extremos prescritos permanecen exactamente en su extremo.

## Ubicar los generadores necesarios sobre las paredes

Empleamos los [panales para puntos genéricos](PANALES_GENERICOS.md).
En esa construcción, una recta antigua de masa $g\ge3$ recibe un generador de grado $W-g$.
Una clase antigua de peso $g\ge2$ recibe $r$ generadores de grado $W-g-1$.

Si una parte impuesta contiene dos o más clases, es una recta antigua entera.
Colocamos su generador exactamente en el vector $v$ especificado.
La misma recta sólo puede aparecer en dos paredes si contiene dos excepciones.
En ese caso es precisamente la recta de esa pareja.
Las dos elecciones extremas imponen entonces el mismo vector sobre el eje restante.
No puede contener tres excepciones, por independencia.

Para una parte impuesta formada por un único punto $p$ de peso $g$, usamos otro recurso.
Basta situar un generador de su panal que divida a $v$.
Cada exigencia distinta recibe una componente adicional con una sola cara.
Los cortes compartidos en un eje cuentan como una sola exigencia.
El número de componentes adicionales queda acotado independientemente de $r$.

Damos un modelo explícito de componente que alcanza una esquina.
Sea $m=8(K+1)$, donde $K$ supera las masas de las antiguas rectas de $Q$.
Construimos un hexágono de lados $m$ como en PANALES_GENERICOS.
Trasladamos su vértice inicial a $(3m,4m)$.
Desde ese vértice añadimos el tramo vertical hasta $(3m,0)$.
Seguimos horizontalmente hasta $(0,0)$.
Todos los vértices del dibujo quedan en el primer cuadrante.
El extremo $(0,0)$ pertenece al dibujo, con grado uno.
La nueva esquina tiene ramas en direcciones $(-1,0)$ y $(0,1)$.
Sus índices decrecientes son distintos.
El resto del dibujo cumple las mismas condiciones locales que el panal ordinario.
Tiene $13m$ vértices y $13m$ aristas.
Su tamaño permanece constante.

Si $v$ tiene dos coordenadas nulas, usemos esas dos para dibujar el modelo.
Si sólo $v_i=0$, usemos el índice $i$ y otro con coordenada positiva.
La coordenada restante será $k'$.
Ubicamos el extremo $(0,0)$ en $v-e_{k'}$.
Aumentos locales $(x,y)$ en los ejes escogidos disminuyen $k'$ en $x+y$.
Para $r$ grande esa última coordenada de $v$ vale $\Omega(r)$.
Todos los nuevos exponentes son no negativos.
El generador del extremo divide a $v$.

Los dibujos de distintos grupos interiores quedan separados por distancias $\Omega(r)$.
Esto vale entre grupos de una misma pared por la intercalación de genéricos.
Entre distintas paredes, una coordenada interior vale $\Omega(r)$ donde la otra vale cero.
Los dibujos de esquina permanecen en vecindades acotadas de los ejes.
Las exigencias de dos paredes en el mismo eje ya fueron identificadas.
Esto justifica todas las separaciones entre componentes de frontera.

A cada punto antiguo $p$ con $a_p\ge2$ le queda una componente ordinaria.
En ella ponemos $r-13m u_p$ vértices, donde $u_p$ cuenta las componentes adicionales de $p$.
Esta componente tiene $d_p$ caras como en PANALES_GENERICOS.
Sumadas las componentes, quedan exactamente $r$ vértices y $r+d_p-1$ aristas.
Reunimos las componentes ordinarias y los generadores de rectas restantes en el interior.
Podemos situar sus franjas cerca de $x=W/8,y=W/4$, con los desplazamientos verticales acotados habituales.
Cada ancho es hasta $r/(d_p+1)+O(1)\le r/3+O(1)$.
Así las tres coordenadas en esas franjas crecen linealmente con $r$.
La distancia entre franjas puede fijarse mayor que $4K+4$.
Esto preserva la prueba del histograma y de la pureza de los panales.

Obtenemos un certificado $I$ para $Q$.
Cada generador requerido del complemento de $E_i$ queda prohibido por construcción.
Por tanto la proyección de $I$ a cada pared cabe en $E_i$.

## Dilatar y agregar las excepciones

Al reemplazar cada monomio del ideal por un cubo de lado $b$, obtenemos el certificado dilatado.
La dilatación de $E_i$ corresponde exactamente a multiplicar por $b$ todas sus partes.
Las inclusiones de las paredes se conservan.
Las partes extremas prescritas proporcionan los intervalos de las dobles contracciones.
En efecto, sobre el eje restante la longitud es $b(W-g_{ij})$ si hay un grupo común.
Con grupo vacío, el intervalo tiene longitud $bW$ y contiene ambas secciones.
Aplicamos el [pegado por cubo](../raiz/CUBO.md), cuya identidad por soportes permite cualquier núcleo ponderado.
El argumento de las paredes usa solamente las inclusiones verificadas y los extremos comunes.
Los espesores de las caras son las multiplicidades reales de las excepciones.
La construcción da el certificado buscado. □

No se deduce el enunciado para tres excepciones colineales, ni para cuatro excepciones generales.
La condición de divisibilidad del resto permite la dilatación de la semilla.

El [control de una pared](pared_con_un_residuo.py) examinó seis núcleos racionales.
Verificó diez esquinas requeridas y 3.080.268 monomios prohibidos. [Registro](pared_con_un_residuo.log).
El [control simultáneo](tres_paredes_de_panales.py) reconstruye las tres contracciones.
Compara además la identidad del cubo mediante cuatro evaluaciones modulares. [Registro](tres_paredes_de_panales.log).

La [auditoría independiente](../local/rev_ganchos_de_pared.py) reconstruyó diez ganchos.
Controló 89.440 monomios prohibidos y 58.635 padres con posibles prolongaciones.
En 34 geometrías comprobó 530 mínimos de pared y ochenta coincidencias axiales. [Registro](../local/rev_ganchos_de_pared.log).

La [revisión independiente](../local/rev_ganchos_de_pared.py) verificó 530 cuadrantes en 34 geometrías.
Incluyó 80 coincidencias sobre ejes y 58.635 padres exteriores. [Registro](../local/rev_ganchos_de_pared.log)
