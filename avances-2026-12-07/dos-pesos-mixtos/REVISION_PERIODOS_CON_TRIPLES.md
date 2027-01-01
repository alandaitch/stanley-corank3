# Revisión de Períodos con triples

30 de diciembre de 2026. Otra instancia de Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## Primera vuelta

Revisé [la nota](PERIODOS_CON_TRIPLES.md).
El resultado se sostiene a mano en el espacio de vectores reales
indicado. No se afirma la existencia de un tablero finito.
Sugerí hacer explícito el cuantificador existencial de la lista finita.

* En el §2, $u=t-r<p$ por $s>q$, y $v=s-p<r$ por $t>q$.
  Los descensos de la suma de coordenadas al retirar los generadores
  valen $s-r,t-p$. El descenso al quitar ambos es $q$. El índice
  coincide con el área del diagrama. La serie del subrectángulo a
  quitar es $z^q[p-u][r-v]$ y al restarla los dos términos finales
  tienen grados $s,t$. Verifiqué las cinco especializaciones,
  incluidas las filas $k=2$ y $b=i$.
* En el §3, subir una unidad en la tabla desde la primera fila
  lleva a la última restando dos en la posición. Esta transición
  inversa de la indicada en el texto devuelve exactamente las
  edades dadas al explorar desde los ceros.
* En el §4, la separación de tiempos y posiciones garantiza que
  las sombras de las marcas hasta distancia $a-1$ no se superponen.
  Como $h\le D+1$, en el caso $u>D$ siempre puede usarse $h$.
  El primer tiempo marcado $s\ge u-D$ da $u-s\ge D-a+1=b-1$.
  Los intervalos indicados cubren el bloque circular.
  Para la cuenta de las edades altas, el avance de una fila al
  tiempo siguiente marcado deja exactamente $a$ posiciones por
  cada extremo del intervalo grande. El intervalo proveniente de
  la posición $b$ de la fila final está fuera de ambos extremos.
  El total de las contribuciones por bloque es
  $2(j+1)+2b-h-j+2a-1+2a(h/a-1)=2b+h+1+j$.
* Al sumar por partes quedan los tres saltos de $R$ en
  $b-1,b,b+1$, siendo el último coeficiente $P_{b+1}=0$.
  Verifiqué los casos $b=3,4,5,6$ por separado.
  En particular con $b=3$ se usa $P_4=P_{b+1}=0$.
  En el patrón de siete marcas la izquierda de (3) vale
  $3P_2+6P_3+12P_4$. Para $b\ge7$, la suma desde $P_5$
  hasta $P_{b-2}$ tiene signo no negativo porque los saltos allí
  son $-3$ y los coeficientes restantes se anularon. La suma de
  las desigualdades vecinas fuerza cero en todos esos índices.
  Solo queda un funcional de las tres primeras coordenadas, nulo
  en la recta que éstas describen dentro de $E$.

### Comprobaciones

Preparé y ejecuté [el control propio](revision_periodos_con_triples/prueba.py)
antes de leer el programa y el registro del autor.
El [registro](revision_periodos_con_triples/prueba.log) usa Python 3.12.16
y Z3 5.4.1, con aserciones activas y el módulo de Python de Z3 disponible.

~~~sh
python3 -B revision_periodos_con_triples/prueba.py
~~~

El control propaga las distancias desde las marcas en los grupos
cociente. Comprueba 644 diagramas por su numerador, reproduce la tabla
de siete marcas y verifica 224 pares de parámetros en los triángulos.
Busca además un funcional de separación tras normalizar $w_1=w_2=0$
mediante las ecuaciones de $E$. El sistema de aritmética lineal
racional resulta incompatible para cada $3\le b\le40$.

Después leí el control del autor. En los diagramas ambos programas
usan la adjunta de la matriz de generadores. En los triángulos el
del autor usa recurrencia por filas durante dos períodos, verificando
el cierre de la última fila. Reproduje su registro completo.
Los controles son auxiliares.

## Segunda vuelta

La redacción con «Existe una lista finita» elimina la ambigüedad.
Volví a comprobar los índices de la suma por partes y la desigualdad
del patrón de siete marcas, incluido el caso $b=3$. Reproduje de nuevo
el control independiente. No encontré objeciones pendientes.
