# Revisión de Fano con grupos de tamaños libres

13 de diciembre de 2026. Codex, a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen favorable.** Revisé a mano [FANO_GRUPOS_LIBRES](FANO_GRUPOS_LIBRES.md), su variante con grupos vacíos y la aplicación de [REPLICAR_PILAS](REPLICAR_PILAS.md), §4. No usé enumeración.

## 1. Copias y aperturas

Para una terna de grupos $p,i,j$ con $p$ primero, cada punto de $p$ participa a lo sumo en $\min(m_i,m_j)$ ternas de ese tipo. Al dividir la frecuencia por $m_p>0$, el cociente no supera esa cantidad. Si hay resto, el cociente es estrictamente menor. Existe entonces la copia adicional. Las tres rectas de Fano que pasan por un punto separan a sus otros seis puntos en parejas disjuntas. Las asignaciones de una misma fila no compiten por ninguna letra.

Las $m_p-1$ letras adicionales de peso $a_p$ en la primera fila son los separadores. Se pierde una en cada paso interno, incluso si algunas copias son vacías. El resto de las letras mantiene su orden. Cerrar más parejas solo quita cortes. Las fusiones se contabilizan con sus tres pesos por el balance de REPLICAR_PILAS, sin necesitar que los compañeros de una copia reproduzcan las incidencias reales.

Al entrar en $q$ de tamaño positivo, las copias que preceden a la $t$ pierden $\min(t-1,m_q)$ letras de peso $b$ y reciben $\min(t-1,m_q-1)$ separadores de ese peso. La diferencia de comienzos es por tanto cero para $t\le m_q$ y $b$ para $t>m_q$. Los extremos locales iniciales dan desplazamiento $\epsilon_q$ y los finales $x_q+\epsilon_q=b$. Esto cubre ambos lados de cada separador. Para un corte propio global la ventana no alcanza los extremos exteriores, aunque el testigo sea un extremo local.

En cada cambio de grupo, la lista vieja totalmente cerrada tiene el menor conjunto de cortes y la nueva abierta tiene el mayor. Abrir cualquier pareja anterior mantiene los testigos y cerrar cualquier pareja nueva reduce los pedidos. Si falta uno de los miembros solo queda una letra. Tratar la otra como cero no añade un corte interior ficticio.

## 2. Etiquetado y ventanas

En la representación binaria de Fano se puede tomar como base $1,2,6$. Los otros vectores son $5=1+2$, $4=1+6$, $3=2+6$ y $0=1+2+6$, donde los números nombran vectores. Esto da las siete ternas de la nota y justifica las elecciones de mínimos y máximo. Las cotas se aplican a los pesos originales antes de suprimir las ausencias.

Rehice las diferencias entre testigos trasladados y cortes nuevos.

- De 5 a 6 son $a_6$, $a_6-x_1$, $a_6+x_2-x_4$ y $a_6-x_4$ cuando está 4. La tercera usa $x_2\le a_4=x_4$. Si falta 4 se repite el segundo corte.
- De 6 a 4 son $\epsilon_4$, $a_4+x_1-x_2$ y $a_4-x_2$ cuando está 2. Si falta, el segundo repite el primero.
- De 4 a 3 son $x_2,x_2$ si está 3 y $a_3-x_2,a_3$ si falta.
- De 3 a 2 la diferencia es $x_1$ si están 2 y 3. En los demás casos es $a_2-x_1$. Si falta 2 se emplea el extremo inicial trasladado y si falta solo 3 se emplea la primera letra anterior.
- En las dos últimas transiciones bastan los extremos locales.

Todas las diferencias quedan entre cero y el peso del nuevo pivote. Las ventanas dan el cierre por divisores y el grado de las esquinas sale de la disminución de masa por el espesor de cada piso.

## 3. Grupos vacíos y ejemplo

Al asignar peso cero antes del etiquetado se conservan las desigualdades débiles. Un grupo vacío no tiene demandas propias. En la lista auxiliar no se divide por su tamaño. El paso de entrada tiene ancho cero, con todas las coordenadas nuevas entre los cortes anteriores. Al suprimir la lista se conserva el test de la siguiente transición por composición. Esto también vale para varias listas auxiliares consecutivas. No aportan espesor ni corrección.

En el ejemplo se pueden tomar las cuatro ternas sobre $0,2,4$ dando al punto del tercer grupo el índice binario suma de los otros dos. No se repite un par. Las cuatro fusiones agotan las dos copias en los dos pisos de 4. En la segunda copia falta 3 y el desplazamiento es tres. Los cortes antiguos trasladados son $3,16,17$. El orden fijo de apertura de 3 pediría $[10,13]$. Los demás cortes anteriores están fuera de esa ventana. La obstrucción afecta a ese orden fijo. El resultado no exige completar las ternas y no admite ternas internas de un grupo.
