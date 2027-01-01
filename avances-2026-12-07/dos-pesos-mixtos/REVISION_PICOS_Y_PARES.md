# Revisión del reparto entre transporte y parte binaria

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

**Dictamen favorable** para [PICOS_Y_PARES](PICOS_Y_PARES.md). Revisé a mano los pasos nuevos sobre las hipótesis del transporte, las bandas y las paredes citadas en la nota.

## 1. Coste y cardinal

En §2.2 la densidad retirada del intervalo central se reparte por mitades en los dos vecinos. La simetría conserva el primer momento y el total. La elección del entero mayor que $1/\rho$ deja margen entre las densidades y uno. Al redondear en el tramo de posiciones disponibles, el segundo color tiene discrepancia acotada porque se lo redondea en el complemento del primero. Al pasar a todas las posiciones se agregan a lo sumo $a_n$ ausencias. La suma por partes da el error de coste $O(n(a_n+1))$.

La elección $n(a_n+1)=o(l^2)$ permite cambiar el cardinal central en $O(a_n+1)$ sin agotar el margen de coste. Cambia el centro de las sumas admisibles en $O(n(a_n+1))$. La semiamplitud sigue siendo de orden $l^2$. Por tanto se pueden fijar los dos cardinales incluidos los redondeos de §4.1. Los dos intervalos de ajuste son disjuntos y el cambio de recuentos parciales sigue siendo sublineal.

## 2. Unión de los estados

Tras reservar los mayores niveles y $t_1$, la masa es subcuadrática y la amplitud máxima es sublineal. La aplicación de TA al intervalo de instantes que empieza en diez deja libres los seis primeros para las paredes.

Para $B$ de orden cuadrático se obtiene $q=\lfloor2B/n\rfloor$. En cada fila con demanda $d\le q$ vale $\min(j,d)\ge jd/q$ para $j\le q$. Luego hay capacidad para $jn/2$, suficiente para las primeras $j$ cargas. Si $B=o(n^2)$, la lista de desplazamientos del §4.2 da la capacidad por el mismo argumento de indicadores que en TA. Se pueden elegir todos los extremos distintos, pues cada elección excluye solo una cantidad sublineal de posiciones en un intervalo lineal. En ambos casos los incrementos binarios quedan fuera de la zona de TA.

La sustitución en §4.3 se hace en cada prefijo. Dentro del intervalo se conserva el cardinal en todos ellos. Después del intervalo el valor del estado no cambia al sustituir sus instantes. Las dos tablas no se suman en la misma entrada positiva. Así se conserva la bolsa de cada columna. Los saltos de ambos estados en los bordes ya estaban fijados por los de los tramos exteriores. Para el bloque derecho, la diferencia $r-H_Q-H_Y$ tiene la pendiente pedida al usar la identidad de coste y $D_0=o(n^2)$. La holgura de puntos unitarios admite el error uniforme sublineal en el último piso.

## 3. Extremos

Las cadenas retiradas y las dos reservas usan contribuciones disjuntas. La conversión de una masa cuadrática de rectas libres en columnas conserva una cantidad lineal de columnas idénticas con más de la mitad de puntos unitarios. Apartar $C_0n$ rectas no altera esa conclusión. El exceso del refinamiento y el pago de ambas paredes cuestan a lo sumo $(J_0+12)n$ en unos y doses. La cota inferior para $U$ deja $(U-n)/2\ge V$. Los saltos de las franjas y los de las unidades usan intervalos separados. Las reservas de los bloques de borde son de tamaño fijo y pueden evitarse las posiciones ocupadas al aplicar RM. Las dos mitades conservan una proporción positiva de columnas artificiales. Esto verifica las hipótesis usadas al aplicar las bandas.

La conclusión requiere el fondo libre o excepcional cuadrático. Las dos condiciones sobre $s_2$ se usan para que TA quede en un intervalo sublineal.
