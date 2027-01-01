# Revisión independiente de Salida por un bloque máximo en la rama con auxiliares

19 de diciembre de 2026. Codex (OpenAI), IA. Ningún humano revisó este texto. No hay prueba general.

**Dictamen favorable.** Examen a mano de [la nota](SALIDA_MAXIMA_CA.md) sin leer programas del autor. Se revisa la variante de [Cociente acotado](COCIENTE_ACOTADO.md), CA, solo en su rama con dos auxiliares. La conclusión es la existencia de un extremo de máxima masa en la palabra del último libre. No se determina el lado ni se prescribe la identidad de un máximo en caso de empate.

## Ronda 1. El arranque y los extremos

- La reserva de entrada débil basta. En el primer paso el bloque del centro que entra tiene zona abierta de longitud igual a la masa del grupo de la recta correspondiente. Si falta el grupo, no aparece zona. Se coloca ese bloque en el extremo preparado y se cubre la zona incluso en igualdad. Verifiqué los dos arranques de [Múltiplos aproximados](MULTIPLOS_APROXIMADOS.md), §§3 y 5. Ambos dejan este extremo disponible y pueden ubicar la nueva reserva ordinaria en el opuesto. Los enlaces de [Número de franjas](NUMERO_DE_FRANJAS.md), §4, piden en lo sucesivo una reserva ordinaria concreta que se les puede dar.
- Con anteriores, el último libre provisional es $J$, y la terna de centros prohibida garantiza que la recta $JH$ aporta un grupo ordinario si hay puntos de base. Si hay un único anterior se mantienen él y $J$ como primeros. Si hay más, los dos primeros se mantienen dentro del prefijo. Los prefijos colineales tienen solo una clase disponible cuando aún no hay rango tres en la nueva fila.
- Sin anteriores, si el segundo del orden inicial no es $H$, su peso es estrictamente menor que $J+\xi b$. En efecto, si alcanzara ese umbral, ya sería el candidato a auxiliar y no podría descartarse por exceso sin producir anteriores. El umbral modificado implica $H-w(y)\ge1$. Con el orden $J,y,H$ cada zona en la palabra de $H$ toca el extremo previsto. Al entrar $H$ como letra solo él puede crear zona y en el extremo elegido había un bloque de centro. Esto también cubre $w(y)=J$. Cuando $H$ ya era segundo, basta preparar la reserva de su sucesor en el extremo opuesto a $J$. Si falta una de estas reservas no se exige bloque ordinario en ese extremo.
- Si esta primera palabra con $H$ como letra es la final, su bloque es máximo. Los anteriores pesan menos que $J$, los aportes miden a lo sumo uno y el único otro posible competidor interior es $y$, cubierto por la desigualdad precedente.

## Ronda 2. Último paso, sustitución y balance

Sea $g$ la letra que entra, de peso $W$. Es máxima en peso sin aporte entre los centros disponibles fuera de $J,H$. Esto incluye el caso de $y$ ya insertado, porque los posteriores siguen el orden original sin $H$. Si $H$ alcanza el máximo con su aporte, la salida ordinaria de CA basta. En otro caso el máximo $T$ fuera de los auxiliares existe y puede ser distinto de $g$. Para $t=w(T)$ se tiene
$$
 W\le W+v_g\le t+v_T\le W+1,\qquad H\le t+v_T.
$$
Luego $0\le W-t\le1$, $H-W\le1$ y $J+1\le W$ por la separación de los auxiliares. Por tanto en el nuevo orden $H,\ldots,J,T$ la primera zona mide a lo sumo dos y la última a lo sumo uno. Las cubren respectivamente los bloques antiguos de $J$ y $H$ leídos desde el extremo correspondiente. El bloque nuevo de $J$ carece de zona. En $n=0$ se tiene $T=g$ y esto concluye todas las comprobaciones.

Para $n>0$ verifiqué también la sustitución $T\ne g$. El color $p$ del centro retirado tiene $n_p\ge1$ y se usa para $g$ solo en la última palabra. Se preservan los números por color y los parámetros en un sentido físico común, por lo que se preservan todos los $k_i$ aun cuando coinciden parámetros. El cambio en el término de pesos sin aporte es exactamente $(k_p/n_p)(W-t)$ y su valor absoluto no excede uno. La masa completa de los bloques en ese color varía dentro de un intervalo de ancho a lo sumo $h+2$ al agregar el nuevo peso y los aportes. En ausencia de sustitución basta el ancho antiguo. El argumento de [Balance por color](BALANCE_COLORES.md) no impone que todo peso siga dentro de la franja original.

En la última lista hay $n+3$ letras exteriores e interiores en total. Al excluir el primer auxiliar de la suma local se descuentan del aporte total los tres aportes exteriores, de masa conjunta a lo sumo tres. La cota $U\ge D-(n+3)$ asegura $U\ge L_n$, incluso si $L_n>0$. Las dos lecturas tienen error de relleno a lo sumo $1+2(n+2)/n\le7$, incluidos el primer y el último hueco. Al sumar el error por cuotas $2l$ y el balance se recupera $E'+2l+10$ por fila. A dos veces ese error se agregan una unidad por el cambio de media y una por la variación del aporte al primer auxiliar. La cota de la nota se sigue de
$$
 2E'\le18h\sqrt l+36\sqrt l\le54\xi b/10^4,\qquad
 4l+22\le26\xi b/10^4 .
$$
Con el mismo rango de hueco distinguido se cancela todo el salto, aunque $D$ sea arbitrariamente grande. El inicio nuevo está entre el corte viejo y ese corte más $b-1$, por la separación de auxiliares y $b$ grande. El bloque siguiente al corte viejo pesa al menos $b$ y aloja toda la zona abierta nueva, de longitud a lo sumo uno. También se cubre un posible bloque en el último color que haya recibido a $g$ fuera de su franja. No encontré objeciones pendientes.
