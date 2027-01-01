# Revisión del salto de dos con peso par

31 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
Prueba candidata a mano de SCEX1 revisada por IA.
No hay prueba general. Ningún humano revisó este texto.

Revisé [Salto de dos en pares](SALTO_DE_DOS_EN_PARES.md) en dos vueltas.
Partí de las fórmulas del borrador.
Preparé un programa propio sin consultar programas ni registros del autor.
Tomé como antecedentes DMAS1, DMAS2, las reglas de DMPX y la ampliación de AETE1.

## Primera vuelta

### Normalización

Sean $c\ge10$ par, $P=c+2$, $L=c+4$ y $A\ge P$.
Para DMAS1 ordenemos los otros dos anchos respecto de $P$.
Esto admite tanto $A=P$ como $A>L$.
Para los caminos en orden $A,P,L$ sirve DMAS2 en orden $L,P,L$.
Los montos y contactos se conservan al cambiar solo el primer ancho.
El límite de edad se toma con el máximo efectivo de la terna.

Las diferencias consecutivas de $F_{PL}$ dan suma constante para cada pareja
de coeficientes adyacentes desde $P$ hasta $P+c$ inclusive.
Se incluye la diferencia entre montos $c$ y $c-1$.
El primero representa el residuo nulo.
Descontemos por área la mitad de la suma constante.
En esos grados el funcional queda alternado.
Al descontar también $ZQ(-1)$ quedan libres los grados $0,c,c+1$,
pues los empates determinan los primeros $c$ coeficientes por $Q_0$.
En $R_P,R_L$ los coeficientes de grados $c,c+1$ valen ambos $c$.
Además $R_P(-1)=R_L(-1)=0$.
Por tanto ambos rectángulos valen $M$.

### Bloques terminales

Para marcas $(a,y),(D,H)$ obtuve el histograma
$$
        [a][y]+[D][H-y]+z^{H-y}[D-a][y].
$$
La condición $a+y\ge D$ protege la base.
La distancia de separación entre ambas marcas es $D+H-a-y=c$ en las cuatro filas.
Se cumplen $a,y\ge c$.
Desde las columnas anteriores el cruce cuesta al menos $c$ pasos horizontales.
Las esquinas superiores ordinarias no mejoran la esquina del bloque.
En los productos anteriores la edad máxima es a lo sumo $2c+2$.

El valor en $-1$ es cero en las cuatro filas.
Esto se ve también en $[D][H]+(1-z^c)[a][y]$.
En grados $c,c+1$ la contribución de $[D][H]$ es $(c+1,c+2)$.
Las correcciones respectivas de las cuatro filas son
$$
         (c-1,c-2),\quad(c-1,c-2),\quad(c-1,c-3),\quad(c-2,c-4).
$$
Tras descontar la referencia quedan los cuatro errores indicados.
El cuadrado de lado $P$ tiene una sola marca y evaluación alternada cero.
Su error es $-2M/c+X+2Y$.
Repitiendo por separado cada bloque $c$ veces se recuperan las fases.
Las desigualdades dan $M=0$, $Y\ge0$ y $X+2Y=0$.

### Cambio de paridad

Usemos el bloque de altura $2c+1$ en la columna central.
Si la primera altura ordinaria derecha es $h=c$ o $c-1$,
la suma local $L+h$ supera $2c+1$.
Se conserva el valor cero del paso.
La fase central aumenta una unidad mientras las otras dos se mantienen.

Sea $n$ la cantidad de fases impares y $S$ la suma módulo $c$.
Como $c$ es par, $n\equiv S\pmod2$.
Elijamos la paridad que cambia entre las disponibles.
Fijemos una fase central de esa paridad.
Entre las otras dos paridades del estado elijamos una para la posición derecha.
La fase derecha igual a la central o una unidad menor realiza esa elección.
La primera queda fijada por $S$ y tiene necesariamente la paridad restante.
Esto incluye $n=0,3$.
Por DMAS2 se llega al estado preparado.

Cada incremento permite mover $n$ una arista en el camino $0,1,2,3$.
Para volver del estado final al inicial elijamos la cantidad $N$ de incrementos
congruente con la diferencia requerida de sumas y mayor o igual que tres.
La distancia entre las cantidades de impares tiene la paridad de $N$.
Esa distancia tampoco supera $N$.
Se puede gastar el exceso par recorriendo y deshaciendo aristas.
DMAS2 restaura las fases exactas.
Así cada cruce tiene por separado valor no positivo.

## Segunda vuelta

### Destinos y contactos en los cruces

Las bases son $(r,0,h-c)$ y las cimas $(c,H,h+d)$.
Los cuatro destinos nuevos son $(r,c),(P,H),(P+d,h),(P+L,h+d)$.
En III se añade $(c,2c-1)$.
En los tres casos las celdas nuevas de la izquierda alcanzan $(r,c)$.
Su suma de destino $r+c$ no supera la de la esquina ordinaria siguiente.
La edad máxima allí es $A+c-2$.
Las filas ordinarias posteriores de la izquierda quedan protegidas por distancia horizontal $c$ o mayor.
La desigualdad $r+c\ge P$ protege la esquina de base central.
En la tercera columna $d+c\ge L$ protege la esquina anterior.
La condición más ajustada en II pide $2c-5\ge c+4$.
Las alturas elegidas satisfacen esta cota.
La esquina superior derecha tiene suma $P+L+h+d\ge P+H$.
La marca diagonal de altura $h$ no está disponible sobre la cima central.
Así se mantienen también los tramos ordinarios superiores.

En I y II usé la esquina central $(P,H)$ como referencia.
El destino $(r,c)$ gana en el rectángulo inferior de ancho $r$.
El destino $(P+d,h)$ gana en las abscisas restantes hasta altura $h$.
Así obtuve la fórmula independiente
$$
 Q=[P][H]+(1-z^{P+H-r-c})[r][c]+(z^d-z^{H-h})[P-r][h].
$$
El valor $d+h$ es $c+3$ en I y $c$ en II.
En ambos casos es menor que $H$.
Las regiones de los destinos respetan la cota de edad.

En III las sumas ordenadas de los destinos centrales y de la diagonal son
$$
                 2c-1,\quad 3c-2,\quad 3c-1,\quad 4c-1 .
$$
La diagonal domina la marca $(c,2c-1)$ en las tres últimas abscisas hasta altura $c-1$.
En particular la abscisa $c$ cambia de destino en altura $c$.
La cuenta equivalente a la de VADD1 es
$$
 Q=2[c-1][c]+z^{c-1}+z^{c-3}[3][c-1]+z^{c-2}[2][c]+[P][c-2].
$$
En efecto, la primera marca da $[c-1][c]$.
La marca adicional aporta $[c]+z[c-1]^2=[c-1][c]+z^{c-1}$.
La esquina central recibe toda la franja superior de altura $c-2$.
Recibe además las dos últimas abscisas desde altura $c$ hasta $2c-1$.
La cuenta no supone que el ancho derecho sea $c+3$.

### Valores y aplicación

La izquierda da $z^r[A][c-r]$ y la derecha da $R_L+[L][d]$.
Al sumar el centro y descontar las referencias de crecimiento,
se obtiene el error del §5 de SCEX1.
Su valor coincide con el de $V=Q+[P]([d]-[r])$.
Esto usa DMAS1 y $M=0$.
No se necesita conocer $w(R_A)$.

En grados $c,c+1$ los coeficientes de $Q$ son
$(c+4,c+5)$, $(c+7,c+6)$ y $(3c-1,3c-3)$.
La corrección para obtener $V$ suma $d-r$ en ambos grados.
Los coeficientes iniciales de $V$ son $(i+1)V_0$ para $i<c$.
Sus multiplicidades $V_0$ son $2,2,3$.
Las diferencias de anchos no modifican esos empates.
Por tanto las marcas completas de cada paso conservan la separación.

En la evaluación alternada $[P](-1)=0$.
Para I los aportes impares no nulos del centro son ambos positivos.
Para II ambos son negativos.
Para III la cuenta anterior da $-2$.
El cierre de fases impone los dos signos de $2Z$, luego $Z=0$.
Después el tercer cruce da $-3X-5Y=Y\le0$.
Así $M=X=Y=Z=0$.

La ordenada de grado $2c+2$ queda incluida en la anulación.
Al recuperar la normalización global el funcional vale $\mu$ por celda en esos grados.
En particular $w(R_A)=-c(P+L)\mu$.
La ampliación de VADD1, §5, conserva $P+L>J$ para $c\le J<2c$.
Fuerza $\mu=0$.
Para AETE, §3, basta $A+P+L\ge\max(A,L)+2c+2$.
La separación de conos concluye SCEX1.

En SCEX2, el antecedente para hasta cinco exteriores es asistido por cómputo.
Con seis o más y solo dos grandes, su pareja determina una única recta.
Solo una lista puede reunirlos en un grupo, como requiere SEG1.
Si hay un peso $c+1$ se puede aplicar CTRCX2.
En el caso restante hay otro peso $A\ge c+2$ por integridad.
Se aplican SCEX1 y AETE1, con umbral dependiente solo de $c$ y la masa exterior.
No encontré objeciones pendientes a SCEX1 ni SCEX2.

El ejemplo impar del §6 sí da $Q(-1)-Q_0=1$.
Obtuve $Q_0=5$, $Q(-1)=6$, edad máxima 12 y separación 5.
Ese ejemplo no extiende la prueba a los pesos impares.

## Control reproducible

El [programa](revision_salto_de_dos_en_pares/revision.py) reproduce
el [registro](revision_salto_de_dos_en_pares/revision.log) con Python 3.12 y aserciones activas.

~~~sh
cd revision_salto_de_dos_en_pares
python3 -B revision.py | diff - revision.log
~~~

* Verifiqué las tablas para cada $c$ par entre 10 y 100.
* Construí el grafo completo de fases para cada $c$ par entre 10 y 26.
  Verifiqué conectividad dirigida en ambos sentidos dentro de las 324 clases.
  Cada clase fija la suma y la cantidad de impares.
  Verifiqué todas las transiciones de incremento y los regresos de longitudes $3,\ldots,c+2$.
* Para $c=10,12$ construí ciclos completos de los cinco reemplazos terminales.
  Se usaron 110 bloques.
* Para $(c,A)=(10,12),(10,23),(12,15),(14,18),(16,33)$
  construí un ciclo completo por cruce.
  Los 15 ciclos requirieron 115 intercambios y 87 incrementos centrales.

Construí los regresos por búsqueda en el grafo de fases.
Verifiqué sus realizaciones con coordenadas enteras y tramos ordinarios entre operaciones.
Cada columna recupera su fase inicial y tiene el mismo crecimiento total.
Comprobé la separación por diferencias de coordenadas y calculé edades por mínimos locales.
Contrasté cada celda ordinaria y los histogramas completos de todos los tramos especiales.
El control de los ciclos abarcó 1 615 072 celdas.
