# Revisión de Duplicaciones anidadas con emparejamientos arbitrarios

1 de enero de 2027. Revisión por otro agente de IA.
Ningún humano revisó este texto. No hay prueba general.

## Dictamen y alcance

Revisé los argumentos de [DANX1 y DANX2](DUPLICACIONES_ANIDADAS.md) en dos vueltas.
No encontré errores en las pruebas candidatas.
Usé [Banderas de hiperplanos](BANDERAS_DE_HIPERPLANOS.md), §2,
y [Secciones impuras](SECCIONES_IMPURAS.md), §§2–3.
Propuse durante la revisión las dos ramas $q\le b$ del §6.
Para ellas esta lectura no constituye una revisión independiente de la idea.
Véase la [revisión adicional del cierre](REVISION_DUPLICACIONES_ANIDADAS_SEIS.md).
Escribí y ejecuté mi control antes de consultar el programa y el registro de la nota.

## Primera vuelta

En cada fila exterior las parejas se reconocen por la capa de su punto menor.
Un centro y un punto previo de la misma capa solo podrían tener un tercer punto interior.
Ese punto aún falta, así que corresponde una letra sola.
Los extremos de corte no producen sitios.
Si $0<t<M$ y $0\le t'-t\le w$, entonces $0<t'<M+w$.
Así los rectángulos correspondientes a cortes propios siempre se incluyen en otros rectángulos.

### Alternancia e intercalación

Al equilibrar las masas de cada capa se puede emplear su amplitud real.
Si una desviación positiva ya no cabe en el intervalo, toda negativa cabe.
En efecto, cada positiva más el valor absoluto de cualquier negativa es a lo sumo la amplitud.
La suma final es cero y la inversión de la lista cambia el signo de las desviaciones.
Un prefijo de la palabra intercalada toma un prefijo en cada capa.
Los tamaños de esos prefijos dependen solo del índice y del nivel.
Así se suman los errores y se obtiene $[0,4R_i]$ de baja a alta.
Al pasar de alta a baja, la adición a la izquierda desplaza todo el tramo central en $w$.
Los avances quedan en $[w-4R_i,w]$.
Las letras laterales admiten avance cero o $w$ según el lado.
El último punto de $T$ nunca debe pagar una transición.

### Cambio de capa

En la lectura invertida los $2s_i$ turnos impares determinan el prefijo anterior a $G$.
Los $2s_i-1$ pares determinan el sufijo en orden inverso.
Por tanto se puede fijar cualquier palabra abierta con el máximo $x$ borrado.
Al volver a la lectura inicial el avance $d$ se vuelve $w-d$.
En la lectura invertida se compara una lista central baja con una alta.

Cuando $x$ estaba en la primera mitad, la letra $y$ pasa de la segunda a la primera.
Pedí precisar los cortes contiguos a esa letra.
Justo antes de $y$ sirve el fin de $P$, con aumento $w$.
Después de $y$ empieza el tramo central con aumento $w-w_y$.
El error agregado llega a $4R_i\le w_y$, así que se conserva la ventana.
En el sufijo, tras incorporar la primera letra posterior a $y$,
se alcanzó ya el final de la pareja que contenía a $y$.
Los cortes restantes se redondean a la frontera de pareja del lado indicado en la nota.
Si $x$ estaba en la segunda mitad no se traslada ninguna letra.
En ambos casos el último punto de cada capa es un máximo.
El primer centro de la siguiente parte ya estaba fijado al elegir sus mitades.
Así no hay dependencia circular.

En la formulación preliminar el cierre de la recta tenía otras condiciones.
Se comparaban dos listas altas mediante $F_j$ y $a+b+G_{j-1}$.
El error $2R$ sobre la masa de una pareja bastaba bajo aquellas condiciones.
La versión final cambia esa comparación.

## Segunda vuelta

Comprobé las precisiones del §5 y el nuevo §6 con $a,b\ge4R$.
El caso $q>b$ usa una esquina de lados $(L,a)$ ya presente en la losa previa.
La nueva esquina inmediata tiene lados $(b+L-q,a+q)$.
Queda a la izquierda y más arriba en las coordenadas de la sección.
Las demás también respetan el orden estricto.
El exponente de entrada $L+a$ cancela con el de la esquina heredada.
La transición a ella aporta $L+a+b-q$ con signo negativo.
El exponente de salida es $L$.
Esto deja exactamente el numerador bidimensional de las parejas reales y del bloque $a+b$.
La esquina heredada no crea un maximal de grado menor.

Con $q\le b$ y $p>4D_1$ se usa el máximo al final del orden bajo.
Puede elegirse desde el comienzo del orden alto por la regla de equilibrio.
La desviación de esa capa en la lista baja se acota por $q-p$.
Dado que $p\ge\max(4D_1,8R_1)$, resulta $p\ge2D_1+4R_1$.
Por tanto $F_j-G_j$ no supera $q$.
La rotación cubre todos los cortes, incluido $F_m=L$.

Si $p\le4D_1$, al añadir cada pareja, las dos listas de sumas de subconjuntos
tienen saltos internos acotados por $4D_1$.
Si sus intervalos se tocan, la unión tampoco puede tener saltos mayores.
Si no se tocan, la separación es a lo sumo $q-p\le2D_1$.
El umbral $H+4R_1$ no supera la masa de la primera capa.
Esto permite un avance del comienzo del tramo central entre $4R_1$ y $b$.
Los cortes de ese tramo consumen a lo sumo $4R_1$ de dicho avance.
Para los posteriores ya alcanzados por el nuevo extremo central, basta ese mismo extremo.
Los demás utilizan saltos de parejas a lo sumo $q$.
También funciona con una sola capa y tramo central vacío.

Cada duplicación completa cubre las parejas nuevas exactamente una vez.
Los tamaños sucesivos son múltiplos de cuatro y la amplitud total es a lo sumo $dE$.
Así siguen las conclusiones de DANX2 para todas las factorizaciones indicadas.

## Controles

Consultá el [programa independiente](revision_duplicaciones_anidadas/revision.py)
y su [registro](revision_duplicaciones_anidadas/revision.log).
Requieren únicamente Python 3.12 con aserciones activas.

Reconstruí los bloques por incidencia de cada terna con el conjunto ya insertado.
Contrasté los cortes entre filas y calculé las cajas de todos los sitios.
Para cada intervalo entre terceros extremos sucesivos, ordené las cajas activas
por primera coordenada decreciente y acumulé solo los aumentos de altura.
Comparé el numerador completo de su unión con el de las rectas, incluidas las ordinarias.
En la rama de herencia mantuve la caja creada en la fila anterior.
También confronté la cardinalidad de los sitios con el último coeficiente.

| Grupo | Sistemas | Cambios sin traslado | Cambios con traslado | Sitios |
|---|---:|---:|---:|---:|
| Formulación preliminar, incluidos núcleos uniformes | 136 | 89 | 219 | 48 486 |
| Última fila del §6 definitivo | 132 | 73 | 227 | 48 336 |

Se usaron factorizaciones circulares, binarias y por residuos, hasta cuatro capas.
En el segundo grupo hubo 24 herencias, 24 rotaciones y 84 elecciones por subconjunto.
Para estas últimas enumeré todos los subconjuntos de la primera capa de parejas
y comprobé además la cota para cada salto.
Después de terminar mi control reproduje también el registro del programa de la nota.
Los ensayos no se necesitan en la prueba a mano.

~~~sh
python3 -B revision_duplicaciones_anidadas/revision.py | diff - revision_duplicaciones_anidadas/revision.log
~~~
