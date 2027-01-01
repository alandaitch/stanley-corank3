# Un ejemplo de masa treinta y uno

30 de diciembre de 2026. Certificado candidato asistido por cómputo.
No hay prueba general. Ningún humano revisó este texto.

## 1. Geometría y resultado

**Ejemplo EMTU1.** Las condiciones numéricas pendientes de
[Unitarios colineales](COLINEALES_EN_CUATRO.md), CL35, y la
presencia de un grupo de cuatro dobles son compatibles con
exactamente cuatro caídas. El ejemplo siguiente admite un ideal puro.

En una recta $A$ ponemos tres puntos de peso uno $p,q,r$ y dos
de peso dos. Los otros doce puntos, todos de peso dos, forman la
cuadrícula $0\le i<3,\ 0\le j<4$. Ponemos como rectas cada fila
con $p$, cada columna con $q$ y cada clase de $j-i$ módulo cuatro
con $r$. Completamos las parejas faltantes como rectas de tamaño dos.
Son particiones y dos grupos de particiones diferentes tienen a lo
sumo un punto en común, por lo que cada pareja tiene recta única.
Esto define una simplificación de rango tres. Sea $N$ su expansión
por los pesos.

Hay 48 rectas de masa cuatro, nueve de masa siete y tres de masa
nueve. En CL35 se tiene $u=3,y=12,M=N_5=0,k=12,\Delta=1$.
Las dos comparaciones dan $2<4$ y $30>24$. Cada fila contiene
cuatro dobles. Esto solo indica que no se aplican las condiciones
suficientes de CL35 ni su §5.

## 2. Certificado

El vector de independencia de $N^*$ tiene hasta el grado 21
los coeficientes $\binom{j+2}{2}$. Del grado 22 al 28 tiene
$$
           273,\ 291,\ 298,\ 294,\ 279,\ 205,\ 72.
$$
En efecto, hasta el grado 28 el numerador sobre $(1-t)^3$
es $1-3t^{22}-9t^{24}-48t^{27}$, por las masas de recta.
Los términos de puntos tienen grados mayores. Hay cuatro caídas.

Los [72 maximales](maximales_ejemplo_de_masa_treinta_y_uno.txt)
se encontraron por recocido simulado. Cada fila contiene los
tres exponentes efectivos. El [control](control_ejemplo_de_masa_treinta_y_uno.py)
reconstruye las rectas y compara todos los grados enumerando los
divisores sin repetición. El [registro](ejemplo_de_masa_treinta_y_uno.log)
se reproduce con aserciones activas.

~~~sh
python3 -B control_ejemplo_de_masa_treinta_y_uno.py | diff - ejemplo_de_masa_treinta_y_uno.log
~~~
