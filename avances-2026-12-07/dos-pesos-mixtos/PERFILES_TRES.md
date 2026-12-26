# Tres clases. Cotas de amplitud y de residuos para los perfiles completos

19 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch. Ningún humano revisó este texto. No hay prueba general.

## 1. Resultado

Usamos los perfiles completos de [Todos los tipos, §3](TODOS_LOS_TIPOS.md), para tres clases $A,B,C$ de mayor a menor peso, de tamaños $a,b,c$. Escribimos una fila en el orden
$$
 (X,L,S,P,Q,O,U,V)=(BC,BB,CC,p_B,p_C,p_0,s_B,s_C).
$$
Son enteros no negativos que satisfacen
$$
 X+2L+P+U=b,\qquad X+2S+Q+V=c,\qquad P+Q+O=a-1. \tag{1}
$$
En particular $P,Q$ cuentan los dos extremos superiores, sin restringirse a los compañeros ya insertados. Conservamos las sumas de las ocho entradas sobre todas las filas y minimizamos la suma total de cuadrados.

**A mano.** La amplitud de cada entrada entre las filas es a lo sumo dos. Para $L,S$ es a lo sumo uno. Restemos de cada entrada su mínimo común a todas las filas. Sean $B_*,C_*,A_*$ los segundos miembros de (1) tras esas restas. Se cumple
$$
 B_*,C_*\le5,\qquad A_*\le4.
$$

**Con una comprobación finita.** Entre soluciones de igual suma de cuadrados desempatar minimizando lexicográficamente las sumas de los cuadrados de las entradas $P,Q,X,O,U,V$, en ese orden. Se obtienen las siguientes cotas simultáneas. No se usa ninguna geometría en el cálculo.

| $A_*$ | $\max(B_*,C_*)$ | $B_*+C_*$ | Cantidad de perfiles distintos |
|---:|---:|---:|---:|
| 0 | 4 | 6 | 5 |
| 1 | 5 | 8 | 9 |
| 2 | 5 | 8 | 9 |
| 3 | 4 | 7 | 7 |
| 4 | 2 | 4 | 6 |

En particular $A_*+B_*+C_*\le10$. Estas cotas corresponden a quitar **todos** los mínimos, antes de devolver sobrantes de paridad, turnos tardíos o reservas de la construcción. No afirman por sí solas que haya un orden de las filas o que los pagos de $AAi$ se puedan realizar con esos residuos.

## 2. Una diferencia mínima es un recorrido alternado

Sean $d$ la diferencia de dos perfiles y $v$ una solución entera del sistema homogéneo conforme con $d$. Esto significa $v_i d_i\ge0$ y $|v_i|\le |d_i|$ para cada coordenada. Restar $v$ a la primera fila y sumarla a la segunda es lícito. El descenso de cuadrados sería $2v\cdot(d-v)$. Por tanto en un mínimo cada coordenada de $v$ es cero o la coordenada completa de $d$. Al descomponer $d$ en sumandos conformes mínimos no nulos, sus soportes son disjuntos. La descomposición termina porque en cada división propia baja la norma uno.

Para un sumando mínimo usamos el grafo con vértices $B,C,A$. Las coordenadas $X,P,Q$ son aristas entre los vértices correspondientes, $L,S$ son lazos en $B,C$ y $U,V,O$ son medias aristas con un solo extremo en $B,C,A$ respectivamente. Cada coordenada aporta tantas ocurrencias como indique su valor absoluto, todas de su mismo signo. En cada vértice hay tantas incidencias positivas como negativas contando un lazo dos veces. Emparejamos esas incidencias de signos contrarios arbitrariamente.

Las ocurrencias quedan enlazadas en caminos y circuitos alternados. Cada componente da una solución conforme no nula, por lo que hay una sola. Cada visita a un vértice designa el enlace entre dos ocurrencias seguidas. Si un vértice aparece en dos enlaces de igual paridad del recorrido, el tramo entre ambos contiene un número par positivo de ocurrencias. En los enlaces interiores se cancelan las incidencias y las dos incidencias pendientes en ese vértice son opuestas. Esto da una solución conforme propia. En un circuito numeramos sus enlaces una sola vez, sin repetir el inicial. En un camino quedan fuera del tramo al menos las dos medias aristas de las puntas. Ambas situaciones contradicen la minimalidad.

Cada vértice tiene entonces a lo sumo dos visitas y, por tanto, a lo sumo dos incidencias de cada signo. Los lazos tienen coeficiente de valor absoluto a lo sumo uno. Las demás entradas tienen coeficiente de valor absoluto a lo sumo dos. Como los soportes de los sumandos son disjuntos, esas cotas pasan a $d$.

## 3. Prueba a mano para los tres inventarios

Tomando una fila donde $P$ alcanza su mínimo, en el tercer miembro restan a lo sumo $2+2=4$. En el primero son cuatro contribuciones $X,2L,P,U$ de amplitud a lo sumo dos cada una. En una fila que realiza un mínimo restan a lo sumo seis. Si el residuo fuera seis, cada mínimo se realizaría con las otras tres contribuciones iguales a dos tras las restas.

Necesitamos dos hechos sobre diferencias en el orden de §1.

1. Si $d_X=-2,d_P=2,d_U=d_L=0$ entonces $d=(-2,0,1,2,0,-2,0,0)$.
2. Si $d_X=-2,d_U=2,d_P=d_L=0$ entonces $d=(-2,0,1,0,0,0,2,0)$.

En ambos casos $d_V=2-d_Q-2d_S$. Para 1, $d_O=-2-d_Q$ obliga a $d_Q\le0$. Si $d_Q=-1$ o $-2$, las cotas obligan a $d_S=1$ y $d_V=-d_Q$. Para $-1$ sirve el vector conforme $(-1,0,0,1,0,-1,0,1)$ y para $-2$ sirve $(-1,0,0,1,-1,0,0,2)$. Ambos tienen la primera coordenada parcial, contradiciendo el mínimo. Con $d_Q=0$ queda $d_S=0$ o $1$. La primera posibilidad haría todas las diferencias pares y distintas de cero en conjunto, imposible por promediación.

Para 2, $d_O=-d_Q$. Si $d_Q>0$, el vector $(-1,0,0,0,1,-1,1,0)$ es conforme y contradice el mínimo. Si $d_Q<0$ se tiene $d_V\ge1$ y sirve $(-1,0,0,0,0,0,1,1)$. Con $d_Q=0$ se concluye como en 1.

Volvamos al residuo seis. La fila que minimiza $X$ menos la que minimiza $P$ da exactamente el caso 1, y menos la que minimiza $U$ da el caso 2. Restar ambas diferencias produce una diferencia no nula con todas las coordenadas pares, imposible. Queda $B_*\le5$. Intercambiando $B,C$ se obtiene $C_*\le5$.

## 4. Comprobación de la tabla

El programa [control_perfiles_tres.py](control_perfiles_tres.py) no usa catálogos ni un solucionador externo. Se ejecuta con `python3 -B control_perfiles_tres.py`. Su [registro](control_perfiles_tres.log) da la tabla de §1.

- Genera las diferencias no nulas por las cotas del §2. Se eligen $X,L,S,P,Q$ y se despejan $O,U,V$. Quedan 368 vectores. Se descartan los que tienen un sumando conforme que deja alguna coordenada parcial. Quedan 132 posibles.
- Trasladamos una fila distinguida al origen. Las demás filas distintas de ella son vectores de esos 132. Elegimos cada subconjunto una sola vez y exigimos que toda diferencia pertenezca también a esa lista. La prueba no distingue multiplicidades, porque las mejoras que usa necesitan una sola copia de cada fila.
- Dada una familia parcial, se le restan sus mínimos. En cada par normalizado $u,v$ consideramos reemplazar la diferencia $d=u-v$ por una diferencia $e$ de las 368 iniciales o cero. Si $d,e$ coinciden módulo dos y $|e_i|\le u_i+v_i$ para todo $i$, las nuevas filas $(u+v\pm e)/2$ son enteras no negativas y respetan (1). Por la identidad del paralelogramo, el criterio de descenso es comparar lexicográficamente
$$
      \left(\|e\|^2,e_P^2,e_Q^2,e_X^2,e_O^2,e_U^2,e_V^2\right)
$$
con la misma tupla para $d$. Si se mejora, la familia es imposible. En cualquier familia más grande o en los perfiles verdaderos se pueden devolver los mínimos comunes quitados en este paso. Volver a sumar las mismas cantidades a las dos filas no modifica la diferencia de costos, pues las sumas por coordenada se conservaron. Esto justifica la poda con familias parciales.
- Cada vez que la familia pasa estas condiciones registramos sus tres inventarios y su tamaño. No hace falta que los tests sean suficientes para la optimalidad. Se enumeraron 30 456 familias distinguiendo el origen e incluyendo la constante.

## 5. Límites que muestran los propios perfiles

Las amplitudes dos y uno ya se alcanzan entre dos patrones que sustituyen un lazo por dos sueltas. Los ejemplos siguientes son de minimización sobre perfiles abstractos. No afirman realizabilidad por ternas reales.

**El residuo $A_*=4$.** Tomemos cinco filas, $a-1=4$, $b=c=2$. Usamos con multiplicidades $2,2,1$ los perfiles
$$
 (0,0,1,2,0,2,0,0),\quad(0,0,0,2,2,0,0,0),\quad(0,1,0,0,2,2,0,0).
$$
En toda solución con esos totales se anulan $X,U,V$ y $P,Q$ son cero o dos. También $O$ es par. Las tres entradas $P,Q,O$ tienen total estrictamente menor que diez, así que cada una tiene mínimo cero. El residuo cuatro es inevitable.

**La suma $B_*+C_*=8$ y la suma total diez.** Tomemos cinco filas con $b=c=4$, dos veces la primera de las siguientes y una vez cada una de las otras tres. A todas se les suma dos en la entrada $O$ para llegar a $a-1=4$.
$$
 (0,1,1,1,1,0,1,1),\quad (1,0,1,1,0,1,2,1),\quad
 (1,1,0,1,1,0,0,2),\quad (1,1,1,0,1,1,1,0).
$$
Los totales antes de sumar el dos común son $(3,4,4,4,4,2,5,5)$. Las seis primeras entradas están repartidas tan parejo como es posible. En $U,V$ se pierde dos en suma de cuadrados por cada una, respecto de la distribución constante uno.

Si las seis primeras conservan sus mínimos de cuadrados, entonces $X,P,Q$ son ceros o unos y $X$ coincide con $P$ en valor uno al menos dos veces. Por (1) hay entonces al menos dos $U$ pares, lo cual cuesta al menos dos frente al uno constante. Lo mismo ocurre con $V,Q$. Una mejora estricta necesitaría alterar solo una de las seis primeras distribuciones, con costo dos, y dejar $U=V=1$ en toda fila. Pero esto último exige $P\equiv Q\equiv 1-X\pmod2$ en cada fila. Si $X$ no cambia de distribución y al menos una de $P,Q$ tampoco, esto es imposible. Si solo cambia $X$, entonces $P=Q$ fila por fila y $O$ no puede conservar la distribución óptima de dos treses y tres doses. Por tanto la exhibida minimiza cuadrados. Además minimiza las coordenadas de desempate hasta $O$ por separado. Una vez fijadas esas cuatro distribuciones, $U,V$ ya tienen costo mínimo por el argumento de las paridades. Se alcanzan las sumas anunciadas aun con el desempate.

## 6. Revisión

[Revisión independiente](REVISION_PERFILES_TRES.md) con [otro programa](revision_perfiles_tres.py) y su [registro](revision_perfiles_tres.log). Se obtuvieron 6192 familias sin distinguir el origen y las mismas 30 456 al marcarlo. El revisor además da ejemplos óptimos que alcanzan cada una de las quince cotas de la tabla por separado, para perfiles abstractos. La optimalidad se comprueba por una recurrencia que prescinde de las cotas de amplitud.
