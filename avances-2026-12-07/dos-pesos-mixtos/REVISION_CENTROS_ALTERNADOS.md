# Revisión independiente de los centros alternados

13 de diciembre de 2026. Otra instancia de Codex. Ningún humano revisó este texto.

Revisé a mano [CENTROS_ALTERNADOS](CENTROS_ALTERNADOS.md), incluidos el primer pegado y la variante final. No encontré un hueco en la prueba.

1. Tras restar la media, desde una suma $s$ un positivo $d$ que rebasa $h$ fuerza a cada negativo a ser mayor que $-s$, por la amplitud. Si resta un solo signo, las sumas avanzan monótonamente hacia cero. Invertir el orden cambia los desvíos de signo al pasar a prefijos complementarios. Una sola pareja y la amplitud cero también quedan cubiertas.
2. Las masas de las parejas completadas tienen amplitud a lo sumo $2\Delta$. Con cantidad impar la letra suelta inicial introduce una diferencia de referencias $(1-j/k)(s_A-s_L)$, de signo correcto por el reparto de las posiciones. Las comparaciones cuestan $4\Delta$ y $5\Delta$ respectivamente.
3. Para un corte nuevo de la baja se paga lo que falta hasta el final de la pareja. Para uno nuevo de la alta se retrocede hasta su comienzo. Ambos costos son a lo sumo $B$. En la otra lista sobrevive el corte de referencia aunque se abran otras parejas. Por eso solo importa si se abrieron parejas en la lista anterior.
4. Un corte propio $u$ de la escalera anterior, de masa $L$, necesita un corte $v$ con $u\le v\le u+a$ en la siguiente. Esto equivale a dominar ambos lados $u,L-u$ del rectángulo. Se tiene $0<v<L+a$. Las colas conservan cortes o los aumentan en $a$. Al poner $a$ antes del núcleo, un corte interior de la lista alta requiere en la baja un corte sin desplazar entre $u-a$ y $u$, descontando primero el prefijo común. Al poner $a$ después, la ventana interior va hacia adelante. El peso que interviene es el del centro anterior. El último queda libre en el orden elegido.
5. En la base uniforme las parejas reales disjuntas de la palabra no borran dos cortes sucesivos. Al menos un corte sirve para cada caja de [REDUCCION_PESOS, §5](REDUCCION_PESOS.md). En las inserciones siguientes cada centro antiguo es una letra suelta por la hipótesis sobre las ternas. La losa de [CUATRO_CENTROS_PONDERADOS, §3](CUATRO_CENTROS_PONDERADOS.md) deja como proyección exactamente la escalera nueva. Esto justifica la iteración y también la variante de núcleo con proyección dada.

El ejemplo del corte $25$ descarta la orientación fija para esas listas. La prueba no elimina las cotas de peso. No usé comprobaciones por enumeración.
