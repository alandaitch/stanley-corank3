# Concatenar arbitrariamente muchas componentes sobre un fondo común

Sea $B$ un conjunto de puntos unitarios de una geometría de rango tres.
Particionemos los demás puntos en bloques $E_1,\dots,E_s$, con pesos enteros positivos.
Una pareja entre bloques distintos debe determinar una recta ordinaria.
El fondo puede participar en varios bloques.
Cada recta por un punto excepcional contiene hasta dos puntos del fondo.

En cada $B\cup E_i$ disponemos de una pila que inserta sucesivamente los puntos de $E_i$.
Cada fila ordena los grupos de su contracción, mirando sólo las clases anteriores.
Filas sucesivas deben conservar los cortes mediante ventanas de longitud igual al peso anterior.
Para el primer bloque se requiere además que la primera proyección contenga un certificado de $B$.
Si el fondo tiene rango menor, iniciamos directamente en el primer prefijo de rango tres.
Las filas anteriores tienen como máximo un grupo y, por tanto, ningún corte interior.

**Teorema.** Basta que, para cada bloque salvo el último, valga alguna condición siguiente.

1. El peso $u$ de su último punto cumple $u+1\ge\max_{p\in E_i}w_p$.
2. Su última fila coloca primero todos los grupos con excepcionales y después los grupos puramente unitarios.
   La cantidad total $\delta$ de unidades adjuntas a los grupos del primer tramo satisface $\delta\le u$.

Entonces toda la geometría ponderada admite un ideal puro.
La cantidad de bloques y la cantidad de puntos comunes son arbitrarias.

**Prueba.** Una vez terminado un bloque, fijamos un orden individual de sus clases.
Cada fila futura comienza con todos los bloques terminados en esos órdenes.
Sus clases son individuales en las contracciones futuras, porque las parejas entre bloques son ordinarias.
Después del prefijo permanente usamos la fila local del bloque en curso.
Durante un mismo bloque, los cortes permanentes se conservan.
Los cortes locales sufren una misma traslación $P$, la masa de los bloques anteriores.
El corte adicional $P$ se conserva cuando es interior.
Si una fila local carece de partes, ningún corte local previo necesita esta frontera.
En efecto, aun con fondo vacío, la fila siguiente ya dispone de la clase anterior.

Consideremos el cambio entre dos bloques. Retiremos de la comparación el prefijo permanente previo.
Después de agregar la última clase de peso $u$, tenemos que cubrir cada antiguo corte $c$ en $[c,c+u]$.
En la primera fila del próximo bloque todavía no hay excepcionales propios anteriores.
Encontramos las clases individuales del bloque recién terminado y los grupos de $B$.
Estos últimos miden uno o dos. Bajo la primera condición, todo salto mide a lo sumo $u+1$.
Cada ventana contiene $u+1$ enteros, y ambos extremos son interiores al nuevo total.
Por tanto contiene un corte, para cualquier orden individual elegido.

Bajo la segunda condición ponemos primero el último centro del bloque, de peso $u$.
Después refinamos en clases individuales todos los grupos excepcionales de su última fila.
Mantenemos su orden, apartando las unidades adjuntas.
Un corte del antiguo primer tramo tiene masa $t+\eta$.
Aquí $t$ suma sus clases excepcionales y $0\le\eta\le\delta$ cuenta las unidades adjuntas.
Al terminar su refinamiento aparece un corte de masa $u+t$.
Su desplazamiento es $u-\eta\in[0,u]$, como necesitamos.

Sea $H$ la masa excepcional anterior al último centro.
Un antiguo corte dentro del fondo, o en su frontera, pesa $H+\delta+h$.
La posición relativa $h$ mide el prefijo del antiguo tramo unitario.
Entonces $0\le f=\delta+h<|B|$ si ese corte es propio y está en la frontera o después.
En la nueva partición del fondo está disponible $f$ o, si falta, $f-1$.
Para $f=0$ usamos la frontera del bloque completo.
Así los nuevos cortes tienen masa $H+u+f$ o $H+u+f-1$.
Los desplazamientos son $u$ y $u-1$.
Si no hay fondo, sólo interviene la parte excepcional del argumento.
Cada corte candidato dentro de la ventana propia es automáticamente interior.

En cualquier fila con rango local bajo, los cortes globales del prefijo permanente siguen siendo válidos.
Las ventanas locales vacías no imponen condición adicional.
En el primer aumento a rango tres usamos el prisma de la nueva clase por la escalera previa.
Desde allí cada cambio cumple las ventanas justificadas.
La [recurrencia por eliminación y contracción](MARCAS.md) da el histograma global y la pureza. $\square$

**Familias con pesos independientes.** Consideremos ahora rectas de hasta tres clases cuando tocan algún excepcional.
Las rectas completamente dentro de $B$ siguen siendo arbitrarias.
Se pueden combinar libremente los siguientes tipos de bloques.

- Bloques de hasta seis excepcionales. Ordenamos sus puntos por peso creciente.
  La [construcción por dos extremos](DOS_GRUPOS_EXTREMOS.md) termina con el máximo.
- Bloques de Fano sobre siete excepcionales. Todos sus pares ya tienen una triple interna.
  En las filas certificadas ponemos primero los grupos de Fano y después los del fondo.
  Sus ventanas de Fano se conservan sin traslación.
  La frontera completa avanza por el último peso $u$.
  En el fondo, el corte relativo $h$ o $h-1$ da avance $u$ o $u-1$.
  Así vale la segunda condición con $\delta=0$. [Certificados de Fano](../hall/rev_fano_fondo.log)
- Bloques regulares $8_3$. Las únicas parejas excepcionales disponibles para triples mixtas forman un emparejamiento.
  Su [certificado con el prefijo excepcional](../hall/OCHO_REGULARES_Y_FONDO.md) da $\delta\le1$ para toda fila.
- El último bloque puede tener cualquiera de las [geometrías con hasta ocho excepcionales](OCHO_PESOS_Y_FONDO.md).

Así se admiten arbitrariamente muchos pesos excepcionales en contacto con el mismo fondo unitario.
Una unidad puede compartir rectas con puntos de cualquier cantidad de bloques diferentes.

**Controles.** El [constructor](pegar_componentes_con_fondo.py) verificó 288 bloques sobre 96 espacios genuinos.
Hubo 109 filas terminales regulares con una unidad adjunta.
Reconstruyó 39.531.326 monomios sumados sobre los prefijos de bloques. [Registro](pegar_componentes_con_fondo.log)
El [verificador independiente](../local/rev_componentes_fondo.py) examinó 103 fronteras entre bloques y 88.705 proyecciones.
Incluyó fondos vacíos y unitarios. [Registro](../local/rev_componentes_fondo.log)
