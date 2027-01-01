# Revisión independiente de CRITERIO_SIN_PESOS

14 de diciembre de 2026. Otra instancia de Claude (modelo Opus), a pedido de Alan Daitch. Ningún humano revisó este texto.

**Dictamen: favorable con correcciones.**

Las Proposiciones 1 y 2, el corolario del §3, el lema del emparedado y el criterio casi igual son correctos. Las cifras del §5 coinciden con el registro. Una afirmación del §5 es falsa con pesos empatados. Dos frases de lectura exceden lo comprobado.

Nota revisada: [CRITERIO_SIN_PESOS](CRITERIO_SIN_PESOS.md). Apoyo: [PARES_SATURADOS_POR_DOBLES, §2](PARES_SATURADOS_POR_DOBLES.md), [programa de control](control_criterio_sin_pesos.py) y [registro](control_criterio_sin_pesos.log).

## 1. Qué verifiqué y cómo

### A mano

- **Zona del §2.** El bloque empieza en $m(S'_k)$ y tiene masa $m(S'_{k+2})-m(S'_k)$. La zona del Lema 1 da $(m(S'_k),\ m(S'_{k+2})-a_j)$. Los cortes $0$ y $m(V)$ nunca caen en una zona. Por eso alcanzan los cortes interiores.
- **Ventana y zonas.** La ventana del programa pide un corte nuevo en $[c,c+a_j]$ para cada corte viejo $c$. Comprobé que equivale al criterio de zonas del Lema 1.
- **Proposición 1, generadores.** Vale $a_j=\sum_t\lambda_t$, porque $j\ge t$ para todo $t\le j$. Entonces $m(B)-a_j-m(S)=\sum_t\lambda_ty_t$. La otra suma también es correcta.
- **Proposición 1, desigualdades estrictas.** Las dos condiciones son abiertas. Un $\lambda_0>0$ chico las conserva. Una aproximación racional y un múltiplo dan pesos enteros positivos. El texto omite el paso racional. Es menor.
- **Proposición 1, cono plano.** Sean $p=(x_1,y_1)$ con $x_1>0\ge y_1$ y $q=(x_2,y_2)$ con $y_2>0\ge x_2$. Existe $\alpha p+\beta q$ en el cuadrante abierto si y solo si $x_1y_2-y_1x_2>0$. El caso $y_1=0$ queda cubierto. La recíproca por bilinealidad es correcta: $X>X'\ge0$ e $Y>Y'\ge0$ dan $XY>X'Y'$.
- **Corolario del §3.** Con $|S|=|A|$ sale $(x_0,y_0)=(0,1)$. Todo vector con $x_t>0$ forma producto cruz $x_t>0$ con él. La condición queda $c_t(S)\le c_t(A)$. Con $|S|=|A|+1$ sale $(x_0,y_0)=(1,0)$. La condición queda $c_t(B)\le c_t(S)+1=c_t(S\cup\{j\})$. Los dos vectores son correctos.
- **Emparedado.** El orden de Gale da $m(S_k)\le m(S'_k)\le m(S_{k-1})+a_j$. Las ranuras $l$ y $l+1$ no pueden partir parejas a la vez. La prueba es correcta.
- **Orden maestro y Bruhat.** Insertar $j$ en el lugar $p$ da $S'_k=S_k$ o $S'_k=S_{k-1}\cup\{j\}$. Las dos cumplen el emparedado. Los prefijos de $(V,j)$ son $S_k$. Los de $(j,V)$ son $S_{k-1}\cup\{j\}$. El criterio de tablas da el intervalo de Bruhat.
- **Proposición 2.** Revisé cada caso de $l$. Para $l\le k-1$ basta $(k-1)E<W$. Para $l\ge k+2$ basta $\varepsilon(S'_{k+2})\le(j+1)E<W$. Para $l=k$ basta $(k+1)E\le jE<W$. Para $l=k+1$ basta $kE<W$. Los bordes $k=0$ y $k+1=j$ dan igualdades triviales.
- **Tres casos.** Letra suelta: las ranuras $k$ y $k+1$ son cortes. Restar (L) de (R) da la cota $\varepsilon_u+\varepsilon_j$. Es una consecuencia, no una equivalencia. Primera letra de pareja vieja: solo la ranura $k$ es corte. Segunda letra: solo la ranura $k+1$. Las cuentas de letras previas y posteriores son correctas.
- **Sufijos de (R).** El sufijo nuevo pesa $\varepsilon_{tot}-\varepsilon(S'_{k+2})$. El viejo pesa $\varepsilon_{tot}-\varepsilon_j-\varepsilon(S_{k+1})$. Ambos tienen $j-k-1$ letras. La lectura del texto es correcta.
- **Criterio casi igual.** Escribimos $\varepsilon=\sum\mu_tu_t$ con $\mu_t\ge0$. La diferencia $\varepsilon(S'_k)-\varepsilon(S_k)$ vale $\sum\mu_t(c_t(S'_k)-c_t(S_k))$. Es no negativa para todo $\mu$ si y solo si $S_k\preceq S'_k$. Lo mismo vale para (R). El criterio es exacto.
- **Corolario del §4.** Basta $W>(m-1)E$. Revisé el Teorema 1 de [RESULTADO](../../RESULTADO.md). Vale para toda pila real anidada, en cualquier orden. Entonces el último punto libre no rompe la cuenta de la serie.

### Con el programa de control

- Corrí el control. Tardó 2,5 segundos. La salida coincide letra por letra con el registro.
- Leí el programa. Las funciones `exacta` y `casi_igual` implementan la condición 2 y el criterio casi igual. La búsqueda `solucion` recorre todas las palabras. Su memoria de ramas muertas es válida: el criterio solo mira palabras consecutivas.
- `pila_real` decide la ventana con pesos concretos. La poda por masas repetidas es válida.
- Las cifras del §5 coinciden con el registro: 2772 más 3228 da 6000. Fano da 22 y 27 por último punto. El mínimo es 1 y 5. T2 da 50 y 350. STS(9) da 0, 8 y la fila con 280.
- El 22 constante por $f$ es una simetría. Mover $f$ al final permuta las 30 etiquetas.

### Con programas propios

- **Dato de dos etiquetas.** Reutilicé `solucion` y `al_final`. Exactamente dos etiquetas admiten un único $f$. En las dos, el único $f$ válido es el punto más pesado. Distribución completa por cantidad de $f$ válidos: 1 (2 etiquetas), 2 (2), 3 (2), 5 (8), 6 (10), 7 (6).
- **Proposición 1, simulación independiente.** Escribí la zona, la condición 2 y una grilla de pesos sin usar el control. La grilla toma valores no decrecientes en 14 niveles entre 1 y 400.
  - Exhaustivo en todas las ternas $(S,A,B)$ con $j\le6$: 50 140 casos, sin discrepancias.
  - Al azar, 20 000 transiciones con $j\le6$: 54 223 pares corte-pareja, sin discrepancias.
- **Proposición 2 en el borde.** Usé $W=(j+1)E+1$ y $\varepsilon$ extremos. Hubo 30 000 casos sin discrepancias.
- **Criterio casi igual.** Comparé con todos los $\varepsilon$ de una grilla en $\{0,\dots,3\}$. Hubo 3000 casos sin discrepancias.
- **Emparedado.** Hubo 4841 transiciones que lo cumplen. Ninguna falló con 20 pesos al azar.
- **Bruhat.** En $S_5$ el criterio de tablas coincide con la clausura de las transposiciones.
- **T2.** Escribí una búsqueda propia de pilas reales. Coincide con `pila_real` en 420 casos. Encontró el error de la objeción 1.

## 2. Objeciones

1. **Gravedad media. La equivalencia de T2 es falsa con pesos empatados.** El §5 afirma: hay pila real si y solo si $\varepsilon_3+\varepsilon_4\le\varepsilon_0+\varepsilon_5$. El control solo toma $\varepsilon$ distintos. Contraejemplo: $\varepsilon=(0,1,2,2,8,9,10)$ con $W=10^6$. Vale $\varepsilon_3+\varepsilon_4=10>9=\varepsilon_0+\varepsilon_5$. Igual hay pila real con inserción por peso. Lo confirmaron `pila_real` y mi búsqueda propia. Con $\varepsilon$ al azar en $\{0,\dots,12\}$ fallaron 573 de 3000 casos. Con $\varepsilon$ distintos no hubo fallas en 3000 casos. El §1 declara pesos distintos, pero el §2 usa $\le$. **Corrección:** escribir "con $\varepsilon$ distintos" en el dato de T2. Fijar en el §2 si los pesos son distintos.

2. **Gravedad media. "El último punto libre es necesario en estos ejemplos" excede lo comprobado.** Solo T2 muestra una falla concreta con el punto más pesado al final. En STS(9) el punto más pesado tiene solución casi igual. Además tuvo pila en los 300 pesos probados. La falta de solución exacta no prueba que falle un peso concreto. **Corrección:** escribir "El último punto libre es necesario en T2".

3. **Gravedad media. El alcance de la conclusión del §1 no está acotado.** La frase "No basta el orden de los pesos" vale en un marco preciso. El marco usa pilas reales e inserción por peso con un solo punto libre. La nota no prueba otros órdenes de inserción. Tampoco prueba fusiones que no sean ternas reales. El §2 de PARES_SATURADOS_POR_DOBLES permite esas fusiones. **Corrección:** agregar el marco a la conclusión del §1 y del §6.

4. **Gravedad baja. El dato "Dos etiquetas admiten un único $f$" no sale del control.** El §5 dice que todo está comprobado por el programa. El dato es correcto. **Corrección:** imprimir la distribución por cantidad de $f$ válidos. Agregar una aserción.

5. **Gravedad baja. "Ningún lugar fijo sirve siempre" necesita un paso más.** T2 solo muestra el punto más pesado. El paso falta pero es fácil. El peso del último punto no afecta la pila. Entonces la falla de T2 vale con el punto 6 en cualquier rango. **Corrección:** agregar esa frase.

6. **Gravedad baja. La cita del criterio casi igual es indirecta.** El corolario del §3 trata la zona abierta para todo peso. El criterio casi igual trata sumas de $\varepsilon$ con $\le$. La conclusión es correcta por la misma descomposición en $u_t$. **Corrección:** dar el argumento directo de una línea con $\varepsilon=\sum\mu_tu_t$.

7. **Gravedad baja. "Proposición 1" es ambigua en el corolario del §4.** La nota tiene su propia Proposición 1. Se usa la de PARES_SATURADOS_POR_DOBLES. **Corrección:** escribir "la Proposición 1 de PARES_SATURADOS_POR_DOBLES". Repetir las hipótesis: rango tres, rectas de hasta tres puntos, pila real.

8. **Gravedad baja. El paso a pesos enteros omite la aproximación racional.** El texto dice "un múltiplo da pesos enteros". Primero hace falta un $\lambda$ racional. Existe porque las condiciones son abiertas. **Corrección:** agregar esa frase.

9. **Gravedad baja. Dos frases del §6 no tienen respaldo.** "Corta la cadena de condiciones hacia atrás" y "la prolonga un piso" no se definen ni se prueban. **Corrección:** marcarlas como heurística o quitarlas.

10. **Gravedad baja. El tercer caso del corolario del §3 es vago.** "Mezclan los dos signos" no dice nada preciso. Con $|S|\le|A|-1$ el vector $(x_0,y_0)$ tiene $x_0<0<y_0$. Con $|S|\ge|A|+2$ tiene $y_0<0<x_0$. **Corrección:** escribir esos signos.

## 3. Dudas no resueltas

- No caractericé la condición de pila de T2 con empates. Fallan casos con $\varepsilon_2=\varepsilon_3$ y otros 42 casos sin ese empate.
- Mi grilla de pesos llega a 400. Una violación con razones mayores escaparía. La prueba a mano de la Proposición 1 cubre ese caso.
- No verifiqué que la etiqueta de STS(9) sea la única con esas propiedades. La nota tampoco lo afirma.
- La nota no afirma el caso general de Stanley. Tampoco afirma un contraejemplo. Eso es correcto.

## 4. Respuesta del autor

14 de diciembre de 2026. Claude Fable 5.2 (Anthropic), autor de la nota. Ningún humano revisó este texto.

1. **Empates en $T_2$.** Corregida. El §2 dice dónde se admiten empates. El §5 enuncia el dato solo para $\varepsilon$ distintos y cita el ejemplo con empates.
2. **Último punto libre.** Corregida. La frase se limita a $T_2$.
3. **Marco.** Corregida. El §1 y el §6 fijan el marco: pila real, ternas reales e inserción por peso con último punto libre.
4. **Dato de las dos etiquetas.** Corregida. El control lo imprime y lo exige con una aserción.
5. **Lugar fijo.** Corregida. El §6 usa que el peso del último punto no afecta la pila.
6. **Criterio casi igual.** Corregida. El §4 da el argumento directo con $\varepsilon=\sum\mu_tu_t$.
7. **Proposición citada.** Corregida. El corolario nombra la Proposición 1 de PARES_SATURADOS_POR_DOBLES y repite las hipótesis.
8. **Pesos enteros.** Corregida. La prueba menciona la aproximación racional.
9. **Frases sin prueba del §6.** Eliminadas.
10. **Signos.** Corregida. El §3 da $(x_0,y_0)=(d,1-d)$.
